"""Offline tests; run with ComfyUI on the Python path."""
from io import BytesIO, StringIO
import unittest
from unittest.mock import patch

from PIL import Image
import requests

from toolkit_grsai.api_client import GrsaiAPI, GrsaiAPIError
from toolkit_grsai.utils import download_image, download_result_media


URL = "https://file1.aitohumanize.com/file/test?signature=fixture"


def response(data, status=200):
    result = requests.Response()
    result.status_code = status
    result.raw = BytesIO(data)
    return result


class GrsaiMediaTests(unittest.TestCase):
    def setUp(self):
        self.api = GrsaiAPI("fixture-key")
        self.addCleanup(self.api.session.close)
        send = patch.object(requests.Session, "send")
        self.send = send.start()
        self.addCleanup(send.stop)

    def test_image_models_and_video_use_unauthenticated_downloads(self):
        png = BytesIO()
        Image.new("RGBA", (2, 3), (1, 2, 3, 100)).save(png, "PNG")
        self.send.side_effect = [response(png.getvalue()) for _ in range(3)] + [response(b"video")]
        payload = {"status": "succeeded", "results": [{"url": URL}]}
        with patch.object(self.api, "_make_request", return_value=payload):
            for generate in (self.api.gpt_image_generate_image, self.api.banana_generate_image):
                images, urls, errors = generate("test")
                self.assertEqual((urls, errors), ([URL], []))
                self.assertEqual(images[0].getpixel((0, 0)), (1, 2, 3, 100))
        self.assertEqual(self.api.download_banana3_image(URL).read(), png.getvalue())
        self.assertEqual(self.api.download_video(URL).read(), b"video")
        for call in self.send.call_args_list:
            self.assertEqual(call.args[0].url, URL)
            self.assertNotIn("Authorization", call.args[0].headers)
            self.assertFalse(call.kwargs["allow_redirects"])
            self.assertTrue(call.kwargs["stream"])
            self.assertTrue(call.kwargs["timeout"])

    def test_reject_untrusted_media_before_network(self):
        for url in (
            "http://file1.aitohumanize.com/a", "https://127.0.0.1/a",
            "https://aitohumanize.com.example.org/a", "https://user@aitohumanize.com/a",
            "https://example.org\\.aitohumanize.com/a", "https://aitohumanize.com:8080/a",
            "https://[invalid/a", None,
        ):
            with self.subTest(url=url), self.assertRaises(GrsaiAPIError):
                self.api.download_video(url)
        self.assertIsNone(download_image("https://localhost/"))
        self.send.assert_not_called()

    def test_reject_redirect_empty_and_oversize_streams(self):
        self.send.side_effect = [response(b"redirect", 302), response(b""), response(b"x" * (1024 ** 2 + 1))]
        for message in ("HTTP 302", "空", "1 MiB"):
            with self.assertRaisesRegex(GrsaiAPIError, message):
                download_result_media(URL, "图片", 1)

    def test_download_error_does_not_log_signed_url(self):
        self.send.side_effect = requests.Timeout(URL)
        with self.assertRaises(GrsaiAPIError) as error:
            self.api.download_video(URL)
        self.assertNotIn("signature", str(error.exception))
        with patch("sys.stdout", new_callable=StringIO) as log:
            self.assertIsNone(download_image(URL))
        self.assertNotIn("signature", log.getvalue())
