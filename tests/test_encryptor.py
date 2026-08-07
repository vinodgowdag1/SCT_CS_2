import sys
import unittest
from PIL import Image
import os

# Add src directory to system path for import resolution
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from pixel_encryptor.core import PixelEncryptor
from pixel_encryptor.utils import derive_seed_from_key


def get_pixels(img):
    if hasattr(img, 'get_flattened_data'):
        return list(img.get_flattened_data())
    return list(img.getdata())


class TestPixelEncryptor(unittest.TestCase):
    def setUp(self):
        """Create test synthetic images in RGB, RGBA, and L modes."""
        self.key = "TestSecretKey123"
        self.encryptor = PixelEncryptor(self.key)

        # Create small test pattern image (10x10 RGB)
        self.rgb_img = Image.new("RGB", (10, 10), color=(120, 200, 50))
        # Add varying pixel values
        pixels = [((i * 15) % 256, (i * 27) % 256, (i * 42) % 256) for i in range(100)]
        self.rgb_img.putdata(pixels)

        # Create 10x10 RGBA image
        self.rgba_img = Image.new("RGBA", (10, 10), color=(100, 150, 200, 255))

        # Create 10x10 Grayscale image
        self.gray_img = Image.new("L", (10, 10), color=128)

    def test_key_derivation(self):
        """Test key hashing returns deterministic seeds."""
        seed1 = derive_seed_from_key("SecretKey")
        seed2 = derive_seed_from_key("SecretKey")
        seed3 = derive_seed_from_key("DifferentKey")

        self.assertEqual(seed1, seed2)
        self.assertNotEqual(seed1, seed3)

    def test_xor_reversibility(self):
        """Test XOR encryption and decryption restores exact original bytes."""
        enc = self.encryptor.encrypt(self.rgb_img, method="xor")
        dec = self.encryptor.decrypt(enc, method="xor")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_swap_reversibility(self):
        """Test pixel position swapping and inverse un-swapping."""
        enc = self.encryptor.encrypt(self.rgb_img, method="swap")
        # Ensure pixel data changed positions
        self.assertNotEqual(get_pixels(self.rgb_img), get_pixels(enc))

        dec = self.encryptor.decrypt(enc, method="swap")
        # Ensure exact restoration
        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_math_reversibility(self):
        """Test modulo math transformation encryption and decryption."""
        enc = self.encryptor.encrypt(self.rgb_img, method="math")
        dec = self.encryptor.decrypt(enc, method="math")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_all_chained_reversibility(self):
        """Test chained encryption (Swap -> Math -> XOR) and decryption."""
        enc = self.encryptor.encrypt(self.rgb_img, method="all")
        dec = self.encryptor.decrypt(enc, method="all")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_wrong_key_decryption_fails(self):
        """Test decrypting with an incorrect key produces scrambled data."""
        enc = self.encryptor.encrypt(self.rgb_img, method="xor")
        
        wrong_encryptor = PixelEncryptor("WrongKey456")
        bad_dec = wrong_encryptor.decrypt(enc, method="xor")

        self.assertNotEqual(get_pixels(self.rgb_img), get_pixels(bad_dec))

    def test_web_base64_encryption(self):
        """Test base64 image payload encryption used by localhost web server."""
        import io, base64
        buf = io.BytesIO()
        self.rgb_img.save(buf, format="PNG")
        b64_str = base64.b64encode(buf.getvalue()).decode("utf-8")

        # Decode base64 and encrypt
        decoded_bytes = base64.b64decode(b64_str)
        input_img = Image.open(io.BytesIO(decoded_bytes))

        enc = self.encryptor.encrypt(input_img, method="xor")
        dec = self.encryptor.decrypt(enc, method="xor")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))


if __name__ == "__main__":
    unittest.main()
