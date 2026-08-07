"""
Pixel Image Encryption Package
-------------------------------
Provides pixel manipulation utilities including bitwise XOR stream cipher,
seed-based pixel position shuffling, and modulo arithmetic transformations.
"""

from .core import PixelEncryptor
from .utils import load_image, save_image

__version__ = "1.0.0"
__all__ = ["PixelEncryptor", "load_image", "save_image"]
