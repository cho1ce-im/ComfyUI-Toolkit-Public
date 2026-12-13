# ComfyUI Toolkit · 公开分发版

一次安装 **GrsAI、OpenAI 官方 Images、QuickRouter** 的 API 节点，以及 [22 个示例工作流](./example_workflows)。无需 GitHub 账号，不需要下载本地生成模型。

- **GrsAI**：GPT Image、Nano Banana 2／3／Pro 文生图与参考图编辑；视频节点支持 Wan、MiniMax H3、Agnes、HappyWan，有文生、图生和首尾帧示例。
- **OpenAI 官方**：GPT Image 文生图与参考图编辑，直连 OpenAI Images API。
- **QuickRouter**：GPT Image、Nano Banana 文生图与参考图编辑。

## 第一次安装

1. **用过旧分享包或私库版本**：先关闭 ComfyUI，把旧的 `ComfyUI-GrsAI`、`ComfyUI-Custom-Endpoint-Nodes` 或 `ComfyUI-Toolkit` 及同类副本移出 `custom_nodes`。只移插件目录，不要删你的工作流或图片。
2. 打开 **ComfyUI-Manager → Install via Git URL**，粘贴：
   ```text
   https://github.com/cho1ce-im/ComfyUI-Toolkit-Public.git
   ```
3. **重启 ComfyUI 后刷新网页**。点左侧 **工作流**，展开 **GrsAI（16）**、**OpenAI 官方（2）** 或 **QuickRouter（4）**。在蓝色节点填自己的 API Key；参考图工作流先上传素材。发起生成才会计费。

**Manager 禁止安装未登记的 Git 地址？** 保留现有安全设置，请维护者把这个可信仓库用 Git 克隆到 ComfyUI 的 `custom_nodes`，然后重启。公共仓库克隆不需要 GitHub 登录：

```powershell
# 在 ComfyUI 的 custom_nodes 目录内，仅首次执行
git clone https://github.com/cho1ce-im/ComfyUI-Toolkit-Public.git
```

请勿用 **Download ZIP** 代替可更新的 Git 安装。若环境确实缺 Python 依赖，请维护者用 ComfyUI 自己的 Python 安装 `requirements.txt`；不要重新安装或替换其 PyTorch。

## 以后更新

更新插件 → 重启 ComfyUI → 刷新网页。Manager 如有单项 **Update** 就点它；找不到时，可在插件目录运行 `git pull --ff-only`。

从 1.1.0 起，每次启动都会从插件自带的 `example_workflows` 补齐左侧缺少的示例，无需单独下载。已有同名文件不改、不删。删除或改名后，下次启动会补回原名示例。要看同名示例的新版，请从 **模板** 打开，或先把自己的版本另存并移走旧文件。

同步只在本机进行，不读取个人工作流内容。默认位置是 `ComfyUI/user/default/workflows/`；自定义用户目录及已注册的多用户按各自目录同步。

公开仓库、模板和安装包里没有 API Key，也不包含原始参考图。请不要把含密钥的工作流或截图提交到此仓库。

1.1.0 的 GrsAI 节点只用节点传入的密钥，不加载 .env 文件或读写系统密钥。运行时按需调用所选平台。GrsAI 结果只从 aitohumanize.com 及其子域通过 HTTPS 下载，不转发 API 密钥、不跟随重定向。单张图片上限 64 MiB，单个视频上限 256 MiB。下载失败时先到 GrsAI 日志取回结果，避免重复计费。

[ComfyUI-Manager 官方说明](https://github.com/Comfy-Org/ComfyUI-Manager) · [ComfyUI 模板机制](https://docs.comfy.org/custom-nodes/workflow_templates)

## 来源与许可证

- [ComfyUI-GrsAI](https://github.com/31702160136/ComfyUI-GrsAI) · [MIT](./toolkit_grsai/LICENSE)
- [ComfyUI-Custom-Endpoint-Nodes](https://github.com/let-the-name-be-x1/ComfyUI-Custom-Endpoint-Nodes) · [MIT](./toolkit_endpoint/LICENSE)
