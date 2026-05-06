"""Graduate group meeting PPT generator."""

from .model import PresentationConfig, build_default_config
from .generator import create_presentation

__all__ = ["PresentationConfig", "build_default_config", "create_presentation"]
