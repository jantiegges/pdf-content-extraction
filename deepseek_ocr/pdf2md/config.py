# Configuration loading and validation module
"""
Handles YAML configuration loading, validation, and defaults.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Optional, Tuple
import yaml


ModelSize = Literal["tiny", "small", "base", "large", "gundam"]
RunMode = Literal["normal", "refinement"]
ContextStrategy = Literal["coordinates", "visual"]


@dataclass
class ModelConfig:
    """Model configuration settings."""
    name: str = "deepseek-ai/DeepSeek-OCR"
    size: ModelSize = "tiny"
    cache_dir: str = "./models"
    
    @property
    def base_size(self) -> int:
        """Get base_size parameter for the model."""
        sizes = {
            "tiny": 512,
            "small": 640,
            "base": 1024,
            "large": 1280,
            "gundam": 1024,
        }
        return sizes[self.size]
    
    @property
    def image_size(self) -> int:
        """Get image_size parameter for the model."""
        sizes = {
            "tiny": 512,
            "small": 640,
            "base": 1024,
            "large": 1280,
            "gundam": 640,
        }
        return sizes[self.size]
    
    @property
    def crop_mode(self) -> bool:
        """Whether to use crop mode (dynamic resolution)."""
        return self.size == "gundam"


@dataclass
class ProcessingConfig:
    """Processing configuration settings."""
    dpi: int = 144
    max_concurrency: int = 100
    num_workers: int = 64
    skip_repeat: bool = True
    context_strategy: ContextStrategy = "coordinates"
    highlight_color: Tuple[int, int, int] = (255, 0, 0)
    highlight_width: int = 5


@dataclass
class PromptConfig:
    """Prompt configuration settings."""
    ocr: str = (
        "<image>\n<|grounding|>Convert the document to markdown. "
    )
    image_filter: str = (
        "<image>\nAnalyze this image and classify it. Is this a "
        "content-relevant image (diagram, chart, photo, illustration) "
        "or metadata/decoration (logo, icon, decorative element, page number)? "
        "Answer with one word: RELEVANT or METADATA"
    )
    image_description: str = "<image>\nDescribe this image in detail."
    
    # Context-aware prompts with {coords} placeholder
    image_filter_contextual: str = (
        "<image>\n<|grounding|>This document page contains an image at coordinates {coords}. "
        "Is this image relevant for the educational content of the slide"
        "or metadata/decoration (logo, icon, decorative element, page number)? "
        "Answer with one word: RELEVANT or METADATA"
    )
    image_filter_visual: str = (
        "<image>\n<|grounding|>Analyze the image highlighted with a red border in this document. "
        "Is this image relevant for the educational content of the slide"
        "or metadata/decoration (logo, icon, decorative element, page number)? "
        "Answer with one word: RELEVANT or METADATA"
    )
    image_description_contextual: str = (
        "<image>\n<|grounding|>Describe the image at coordinates {coords} in the context of this document. "
    )
    image_description_visual: str = (
        "<image>\n<|grounding|>Describe the image highlighted with a red border in the context of this document. "
    )


@dataclass
class PathConfig:
    """Path configuration settings."""
    input: str = "./input"
    output: str = "./output"


@dataclass
class Config:
    """Main configuration container."""
    model: ModelConfig = field(default_factory=ModelConfig)
    processing: ProcessingConfig = field(default_factory=ProcessingConfig)
    prompts: PromptConfig = field(default_factory=PromptConfig)
    mode: RunMode = "normal"
    paths: PathConfig = field(default_factory=PathConfig)


def load_config(config_path: Optional[Path] = None) -> Config:
    """
    Load configuration from YAML file.
    
    Args:
        config_path: Path to YAML config file. If None, uses defaults.
        
    Returns:
        Config object with loaded or default settings.
    """
    if config_path is None or not config_path.exists():
        return Config()
    
    with open(config_path, "r") as f:
        data = yaml.safe_load(f) or {}
    
    return _parse_config(data)


def _parse_config(data: dict) -> Config:
    """Parse dictionary into Config object."""
    model_data = data.get("model", {})
    processing_data = data.get("processing", {})
    prompts_data = data.get("prompts", {})
    paths_data = data.get("paths", {})
    
    return Config(
        model=ModelConfig(
            name=model_data.get("name", "deepseek-ai/DeepSeek-OCR"),
            size=model_data.get("size", "tiny"),
            cache_dir=model_data.get("cache_dir", "./models"),
        ),
        processing=ProcessingConfig(
            dpi=processing_data.get("dpi", 144),
            max_concurrency=processing_data.get("max_concurrency", 100),
            num_workers=processing_data.get("num_workers", 64),
            skip_repeat=processing_data.get("skip_repeat", True),
            context_strategy=processing_data.get("context_strategy", "coordinates"),
            highlight_color=tuple(processing_data.get("highlight_color", [255, 0, 0])),
            highlight_width=processing_data.get("highlight_width", 5),
        ),
        prompts=PromptConfig(
            ocr=prompts_data.get("ocr", PromptConfig().ocr),
            image_filter=prompts_data.get("image_filter", PromptConfig().image_filter),
            image_description=prompts_data.get("image_description", PromptConfig().image_description),
            image_filter_contextual=prompts_data.get("image_filter_contextual", PromptConfig().image_filter_contextual),
            image_filter_visual=prompts_data.get("image_filter_visual", PromptConfig().image_filter_visual),
            image_description_contextual=prompts_data.get("image_description_contextual", PromptConfig().image_description_contextual),
            image_description_visual=prompts_data.get("image_description_visual", PromptConfig().image_description_visual),
        ),
        mode=data.get("mode", "normal"),
        paths=PathConfig(
            input=paths_data.get("input", "./input"),
            output=paths_data.get("output", "./output"),
        ),
    )


def save_config(config: Config, path: Path) -> None:
    """Save configuration to YAML file."""
    data = {
        "model": {
            "name": config.model.name,
            "size": config.model.size,
            "cache_dir": config.model.cache_dir,
        },
        "processing": {
            "dpi": config.processing.dpi,
            "max_concurrency": config.processing.max_concurrency,
            "num_workers": config.processing.num_workers,
            "skip_repeat": config.processing.skip_repeat,
            "context_strategy": config.processing.context_strategy,
            "highlight_color": list(config.processing.highlight_color),
            "highlight_width": config.processing.highlight_width,
        },
        "prompts": {
            "ocr": config.prompts.ocr,
            "image_filter": config.prompts.image_filter,
            "image_description": config.prompts.image_description,
            "image_filter_contextual": config.prompts.image_filter_contextual,
            "image_filter_visual": config.prompts.image_filter_visual,
            "image_description_contextual": config.prompts.image_description_contextual,
            "image_description_visual": config.prompts.image_description_visual,
        },
        "mode": config.mode,
        "paths": {
            "input": config.paths.input,
            "output": config.paths.output,
        },
    }
    
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False)
