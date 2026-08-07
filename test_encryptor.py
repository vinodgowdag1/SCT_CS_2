import sys
import unittest
from PIL import Image
from core import PixelEncryptor
from utils import derive_seed_from_key


def get_pixels(img):
    if hasattr(img, 'get_flattened_data'):
        return list(img.get_flattened_data())
    return list(img.getdata())


class TestPixelEncryptor(unittest.TestCase):
    def setUp(self):
        self.key = "TestSecretKey123"
        self.encryptor = PixelEncryptor(self.key)

        self.rgb_img = Image.new("RGB", (10, 10), color=(120, 200, 50))
        pixels = [((i * 15) % 256, (i * 27) % 256, (i * 42) % 256) for i in range(100)]
        self.rgb_img.putdata(pixels)

        self.rgba_img = Image.new("RGBA", (10, 10), color=(100, 150, 200, 255))
        self.gray_img = Image.new("L", (10, 10), color=128)

    def test_key_derivation(self):
        seed1 = derive_seed_from_key("SecretKey")
        seed2 = derive_seed_from_key("SecretKey")
        seed3 = derive_seed_from_key("DifferentKey")

        self.assertEqual(seed1, seed2)
        self.assertNotEqual(seed1, seed3)

    def test_xor_reversibility(self):
        enc = self.encryptor.encrypt(self.rgb_img, method="xor")
        dec = self.encryptor.decrypt(enc, method="xor")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_swap_reversibility(self):
        enc = self.encryptor.encrypt(self.rgb_img, method="swap")
        self.assertNotEqual(get_pixels(self.rgb_img), get_pixels(enc))

        dec = self.encryptor.decrypt(enc, method="swap")
        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_math_reversibility(self):
        enc = self.encryptor.encrypt(self.rgb_img, method="math")
        dec = self.encryptor.decrypt(enc, method="math")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_all_chained_reversibility(self):
        enc = self.encryptor.encrypt(self.rgb_img, method="all")
        dec = self.encryptor.decrypt(enc, method="all")

        self.assertEqual(get_pixels(self.rgb_img), get_pixels(dec))

    def test_wrong_key_decryption_fails(self):
        enc = self.encryptor.encrypt(self.rgb_img, method="xor")
        wrong_encryptor = PixelEncryptor("WrongKey456")
        bad_dec = wrong_encryptor.decrypt(enc, method="xor")

        self.assertNotEqual(get_pixels(self.rgb_img), get_pixels(bad_dec))


if __name__ == "__main__":
    unittest.main()
