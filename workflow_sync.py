"""Copy missing examples to the workflow sidebar, never replace a user's file."""
import json
import logging
from pathlib import Path
import re


EXAMPLES = Path(__file__).resolve().parent / "example_workflows"
PROVIDERS = {"grsai": "GrsAI", "openai": "OpenAI 官方", "quickrouter": "QuickRouter"}
MODELS = {
    "gpt-image": "GPT Image",
    "nano-banana": "Nano Banana",
    "nano-banana-2": "Nano Banana 2",
    "nano-banana-3": "Nano Banana 3",
    "nano-banana-pro": "Nano Banana Pro",
    "happywan": "HappyWan",
    "video": "视频",
}
TASKS = {
    "text-to-image": "文生图",
    "image-edit": "参考图编辑",
    "2k-edit": "2K 高清编辑",
    "two-image-merge": "双参考图融合",
    "text-to-video": "文生视频",
    "image-to-video": "图生视频",
    "first-last-frame": "首尾帧生成视频",
}


def sidebar_path(source):
    # Match the original shared pack even if a template's note or title changes.
    prefix, _, stem = source.stem.partition("-")
    provider = PROVIDERS.get(prefix)
    if not provider:
        return Path("ComfyUI-Toolkit") / source.name
    for suffix, task in TASKS.items():
        if stem.endswith("-" + suffix):
            model = stem.removesuffix("-" + suffix)
            label = MODELS.get(model, model.replace("-", " ").title())
            return Path(provider) / f"{provider} - {label} - {task}.json"
    return Path(provider) / source.name


def sync_workflows(user_directory, *, multi_user=False):
    try:
        root = Path(user_directory).resolve()
        users = {"default": "default"}
        if multi_user:
            accounts = root / "users.json"
            if not accounts.is_file():
                return
            users = json.loads(accounts.read_text(encoding="utf-8"))
            if not isinstance(users, dict):
                return
        sources = sorted(EXAMPLES.glob("*.json"))
    except (OSError, ValueError, RuntimeError) as exc:
        logging.warning("[Toolkit] 工作流目录不可用：%s", exc)
        return

    added = 0
    for user in users:
        if user.startswith("__") or not re.fullmatch(r"[A-Za-z0-9_-]+", user):
            continue
        for source in sources:
            target = root / user / "workflows" / sidebar_path(source)
            try:
                if target.exists() or source.is_symlink() or target.parent.resolve() != target.parent:
                    continue
                data = source.read_bytes()
                graph = json.loads(data)
                if not isinstance(graph, dict) or not isinstance(graph.get("nodes"), list):
                    raise ValueError("无效的工作流")
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    output.write(data)
                added += 1
            except FileExistsError:
                continue
            except (OSError, ValueError, RuntimeError) as exc:
                logging.warning("[Toolkit] 跳过工作流 %s：%s", source.name, exc)
    if added:
        logging.info("[Toolkit] 已向工作流列表添加 %d 个示例。", added)
