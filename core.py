import random
from typing import Union
from PIL import Image
from utils import derive_seed_from_key


class PixelEncryptor:
    """Core image encryption engine providing pixel-level manipulation operations."""

    def __init__(self, key: Union[str, int]):
        self.raw_key = key
        self.seed = derive_seed_from_key(key)

    def xor_transform(self, img: Image.Image) -> Image.Image:
        mode = img.mode
        if mode not in ['RGB', 'RGBA', 'L']:
            img = img.convert('RGB')
            mode = 'RGB'

        width, height = img.size
        pixels = bytearray(img.tobytes())
        rng = random.Random(self.seed)

        if mode == 'RGBA':
            for i in range(0, len(pixels), 4):
                pixels[i] ^= rng.randint(0, 255)
                pixels[i + 1] ^= rng.randint(0, 255)
                pixels[i + 2] ^= rng.randint(0, 255)
        else:
            for i in range(len(pixels)):
                pixels[i] ^= rng.randint(0, 255)

        return Image.frombytes(mode, (width, height), bytes(pixels))

    def math_transform(self, img: Image.Image, decrypt: bool = False) -> Image.Image:
        mode = img.mode
        if mode not in ['RGB', 'RGBA', 'L']:
            img = img.convert('RGB')
            mode = 'RGB'

        width, height = img.size
        pixels = bytearray(img.tobytes())
        rng = random.Random(self.seed)

        if mode == 'RGBA':
            for i in range(0, len(pixels), 4):
                shift_r = rng.randint(1, 255)
                shift_g = rng.randint(1, 255)
                shift_b = rng.randint(1, 255)

                if decrypt:
                    pixels[i] = (pixels[i] - shift_r) % 256
                    pixels[i + 1] = (pixels[i + 1] - shift_g) % 256
                    pixels[i + 2] = (pixels[i + 2] - shift_b) % 256
                else:
                    pixels[i] = (pixels[i] + shift_r) % 256
                    pixels[i + 1] = (pixels[i + 1] + shift_g) % 256
                    pixels[i + 2] = (pixels[i + 2] + shift_b) % 256
        else:
            for i in range(len(pixels)):
                shift = rng.randint(1, 255)
                if decrypt:
                    pixels[i] = (pixels[i] - shift) % 256
                else:
                    pixels[i] = (pixels[i] + shift) % 256

        return Image.frombytes(mode, (width, height), bytes(pixels))

    def swap_transform(self, img: Image.Image, decrypt: bool = False) -> Image.Image:
        mode = img.mode
        if mode not in ['RGB', 'RGBA', 'L']:
            img = img.convert('RGB')
            mode = 'RGB'

        width, height = img.size
        if hasattr(img, 'get_flattened_data'):
            pixel_data = list(img.get_flattened_data())
        else:
            pixel_data = list(img.getdata())
        num_pixels = len(pixel_data)

        indices = list(range(num_pixels))
        rng = random.Random(self.seed)

        for i in range(num_pixels - 1, 0, -1):
            j = rng.randint(0, i)
            indices[i], indices[j] = indices[j], indices[i]

        reordered = [None] * num_pixels

        if not decrypt:
            for orig_pos, perm_pos in enumerate(indices):
                reordered[perm_pos] = pixel_data[orig_pos]
        else:
            for orig_pos, perm_pos in enumerate(indices):
                reordered[orig_pos] = pixel_data[perm_pos]

        res_img = Image.new(mode, (width, height))
        res_img.putdata(reordered)
        return res_img

    def encrypt(self, img: Image.Image, method: str = 'xor') -> Image.Image:
        method = method.lower()
        if method == 'xor':
            return self.xor_transform(img)
        elif method == 'swap':
            return self.swap_transform(img, decrypt=False)
        elif method == 'math':
            return self.math_transform(img, decrypt=False)
        elif method == 'all':
            res = self.swap_transform(img, decrypt=False)
            res = self.math_transform(res, decrypt=False)
            res = self.xor_transform(res)
            return res
        else:
            raise ValueError(f"Unknown encryption method '{method}'.")

    def decrypt(self, img: Image.Image, method: str = 'xor') -> Image.Image:
        method = method.lower()
        if method == 'xor':
            return self.xor_transform(img)
        elif method == 'swap':
            return self.swap_transform(img, decrypt=True)
        elif method == 'math':
            return self.math_transform(img, decrypt=True)
        elif method == 'all':
            res = self.xor_transform(img)
            res = self.math_transform(res, decrypt=True)
            res = self.swap_transform(res, decrypt=True)
            return res
        else:
            raise ValueError(f"Unknown decryption method '{method}'.")
