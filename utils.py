import os
from PIL import Image


def load_image(image_path: str) -> Image.Image:
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found at path: '{image_path}'")

    try:
        img = Image.open(image_path)
        img.load()
        return img
    except Exception as e:
        raise ValueError(f"Failed to load image '{image_path}': {str(e)}")


def save_image(img: Image.Image, output_path: str, format_name: str = None) -> None:
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    if not format_name:
        ext = os.path.splitext(output_path)[1].lower()
        if ext in ['.jpg', '.jpeg']:
            format_name = 'JPEG'
        elif ext == '.bmp':
            format_name = 'BMP'
        else:
            format_name = 'PNG'

    img.save(output_path, format=format_name)


def derive_seed_from_key(key: str) -> int:
    if isinstance(key, int):
        return key % 2147483647

    key_str = str(key)
    fnv_offset = 2166136261
    fnv_prime = 16777619
    hash_val = fnv_offset

    for char in key_str:
        hash_val ^= ord(char)
        hash_val = (hash_val * fnv_prime) % 4294967296

    return hash_val
