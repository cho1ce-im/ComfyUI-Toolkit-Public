"""Team GrsAI, OpenAI Images and QuickRouter nodes for ComfyUI."""
import folder_paths
from comfy.cli_args import args

from . import toolkit_endpoint, toolkit_grsai
from .workflow_sync import sync_workflows

NODE_CLASS_MAPPINGS = {
    **toolkit_endpoint.NODE_CLASS_MAPPINGS,
    **toolkit_grsai.NODE_CLASS_MAPPINGS,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    **toolkit_endpoint.NODE_DISPLAY_NAME_MAPPINGS,
    **toolkit_grsai.NODE_DISPLAY_NAME_MAPPINGS,
}
WEB_DIRECTORY = "./web"

sync_workflows(folder_paths.get_user_directory(), multi_user=args.multi_user)

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
