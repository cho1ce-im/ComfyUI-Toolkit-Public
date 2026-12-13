"""GrsAI 模型选项和请求默认值。"""

from typing import Dict, Any


class GrsaiConfig:
    """GrsAI配置管理类"""

    # 默认配置
    DEFAULT_CONFIG = {
        "api_base_url": "https://grsai.dakka.com.cn",
        "model": "flux-kontext-pro",
        "aspect_ratio": "1:1",
        "output_format": "jpeg",
        "safety_tolerance": 2,
        "prompt_upsampling": False,
        "timeout": 300,
    }

    # Flux 节点使用的宽高比选项
    SUPPORTED_ASPECT_RATIOS = [
        "21:9",
        "16:9",
        "3:2",
        "4:3",
        "1:1",
        "3:4",
        "2:3",
        "9:16",
        "9:21",
    ]

    # Nano Banana API 支持的宽高比选项
    SUPPORTED_NANO_BANANA_AR = [
        "auto",
        "1:1",
        "16:9",
        "9:16",
        "4:3",
        "3:4",
        "3:2",
        "2:3",
        "5:4",
        "4:5",
        "21:9",
    ]

    # Nano Banana 模型列表
    SUPPORTED_NANO_BANANA_MODELS = [
        "nano-banana-fast",
        "nano-banana",
        "nano-banana-pro",
        "nano-banana-pro-vt",
        "nano-banana-pro-cl",
        "nano-banana-2.1",
        "nano-banana-2-cl",
        "nano-banana-2-cl-4k",
    ]

    # 支持 imageSize 参数的 Nano Banana 模型
    NANO_BANANA_MODELS_SUPPORTING_IMAGE_SIZE = [
        "nano-banana-pro",
        "nano-banana-pro-vt",
        "nano-banana-pro-cl",
        "nano-banana-2",
        "nano-banana-2.1",
        "nano-banana-2-cl",
    ]

    # Nano Banana PRO / PRO-VT 支持的输出尺寸
    SUPPORTED_NANO_BANANA_SIZES = ["1K", "2K", "4K"]

    # 支持的输出格式
    SUPPORTED_OUTPUT_FORMATS = ["png"]

    def __init__(self):
        self.config = self.DEFAULT_CONFIG.copy()

    def get_config(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        return self.config.get(key, default)

    def set_config(self, key: str, value: Any):
        """设置配置项"""
        self.config[key] = value

    def get_all_config(self) -> Dict[str, Any]:
        """获取所有配置"""
        return self.config.copy()

    def validate_aspect_ratio(self, aspect_ratio: str) -> bool:
        """验证宽高比是否支持"""
        return aspect_ratio in self.SUPPORTED_ASPECT_RATIOS

    def validate_nano_banana_aspect_ratio(self, aspect_ratio: str) -> bool:
        """验证 Nano Banana 宽高比是否支持"""
        return aspect_ratio in self.SUPPORTED_NANO_BANANA_AR

    def validate_nano_banana_image_size(self, image_size: str) -> bool:
        """验证 Nano Banana（PRO/PRO-VT）输出尺寸是否支持"""
        return image_size in self.SUPPORTED_NANO_BANANA_SIZES

    def nano_banana_model_supports_image_size(self, model: str) -> bool:
        """判断 Nano Banana 模型是否支持 imageSize 参数"""
        return model in self.NANO_BANANA_MODELS_SUPPORTING_IMAGE_SIZE

    def validate_output_format(self, output_format: str) -> bool:
        """验证输出格式是否支持"""
        return output_format in self.SUPPORTED_OUTPUT_FORMATS

    def validate_safety_tolerance(self, safety_tolerance: int) -> bool:
        """验证安全容忍度是否在有效范围内"""
        return 0 <= safety_tolerance <= 6


# 全局配置实例
default_config = GrsaiConfig()
