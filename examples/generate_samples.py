import os
import sys
from PIL import Image, ImageDraw

# Add parent src directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from pixel_encryptor.core import PixelEncryptor
from pixel_encryptor.utils import save_image


def create_sample_image(output_path: str):
    """Generate a simple benchmark test image with shapes and text."""
    width, height = 200, 200
    img = Image.new("RGB", (width, height), color=(240, 240, 245))
    draw = ImageDraw.Draw(img)

    # Draw colorful rectangles & circles
    draw.rectangle([20, 20, 90, 90], fill=(235, 64, 52), outline=(180, 20, 20))
    draw.ellipse([110, 20, 180, 90], fill=(52, 168, 83), outline=(20, 120, 40))
    draw.rectangle([20, 110, 180, 180], fill=(66, 133, 244), outline=(20, 80, 200))
    draw.text((35, 140), "SkillCraft Task 02", fill=(255, 255, 255))

    save_image(img, output_path)
    print(f"[+] Sample test image created at: '{output_path}'")
    return img


def run_demo():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    sample_file = os.path.join(script_dir, "sample.png")
    output_dir = os.path.join(script_dir, "output")

    img = create_sample_image(sample_file)
    secret_key = "SkillCraftKey2026"
    encryptor = PixelEncryptor(key=secret_key)

    methods = ["xor", "swap", "math", "all"]

    print("\n--- Running Encryption & Decryption Demo ---")
    for method in methods:
        enc_file = os.path.join(output_dir, f"sample_encrypted_{method}.png")
        dec_file = os.path.join(output_dir, f"sample_decrypted_{method}.png")

        # Encrypt
        enc_img = encryptor.encrypt(img, method=method)
        save_image(enc_img, enc_file)

        # Decrypt
        dec_img = encryptor.decrypt(enc_img, method=method)
        save_image(dec_img, dec_file)

        if hasattr(img, 'get_flattened_data'):
            is_exact = list(img.get_flattened_data()) == list(dec_img.get_flattened_data())
        else:
            is_exact = list(img.getdata()) == list(dec_img.getdata())
        status = "PASSED (100% Bit Match)" if is_exact else "FAILED"
        print(f"[{status}] Method: '{method.upper()}' | Encrypted: {os.path.basename(enc_file)}")

    print("\nDemo execution complete! Check 'examples/output/' directory for result files.")


if __name__ == "__main__":
    run_demo()
