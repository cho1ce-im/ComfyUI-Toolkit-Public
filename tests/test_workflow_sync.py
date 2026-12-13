import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import workflow_sync


class WorkflowSyncTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.sidebar = self.root / "default" / "workflows"

    def test_all_examples_keep_the_shared_pack_names(self):
        workflow_sync.sync_workflows(self.root)
        sources = list(workflow_sync.EXAMPLES.glob("*.json"))
        copies = list(self.sidebar.glob("*/*.json"))
        self.assertGreaterEqual(len(copies), 22)
        self.assertCountEqual([p.read_bytes() for p in copies], [p.read_bytes() for p in sources])
        for name in ("GrsAI/GrsAI - Nano Banana 3 - 参考图编辑.json",
                     "GrsAI/GrsAI - 视频 - 首尾帧生成视频.json",
                     "OpenAI 官方/OpenAI 官方 - GPT Image - 文生图.json",
                     "QuickRouter/QuickRouter - Nano Banana - 文生图.json"):
            self.assertTrue((self.sidebar / name).is_file(), name)

    def test_upgrade_only_adds_missing_files(self):
        examples = self.root / "examples"
        examples.mkdir()
        first = examples / "grsai-nano-banana-3-text-to-image.json"
        first.write_bytes(b'{"nodes":[]}')
        with patch.object(workflow_sync, "EXAMPLES", examples):
            workflow_sync.sync_workflows(self.root)
            existing = self.sidebar / "GrsAI/GrsAI - Nano Banana 3 - 文生图.json"
            existing.write_bytes(b"my edits")
            first.write_bytes(b'{"nodes":[],"revision":2}')
            (examples / "grsai-new-example.json").write_bytes(b'{"nodes":[]}')
            workflow_sync.sync_workflows(self.root)
            workflow_sync.sync_workflows(self.root)
            self.assertEqual(existing.read_bytes(), b"my edits")
            self.assertEqual((existing.parent / "grsai-new-example.json").read_bytes(), b'{"nodes":[]}')
            self.assertEqual(len(list(self.sidebar.rglob("*.json"))), 2)

    def test_only_registered_public_profiles(self):
        users = {"alice_123": "Alice", "bob-456": "Bob", "__system": "system", "../bad": "bad"}
        (self.root / "users.json").write_text(json.dumps(users), encoding="utf-8")
        workflow_sync.sync_workflows(self.root, multi_user=True)
        for user in ("alice_123", "bob-456"):
            self.assertTrue((self.root / user / "workflows/GrsAI").is_dir())
        self.assertFalse((self.root / "__system").exists())
        self.assertFalse(self.sidebar.exists())
