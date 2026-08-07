import os
import sys
from PIL import Image, ImageDraw
from core import PixelEncryptor
from utils import save_image


def create_sample_image(output_path: str):
    width, height = 200, 200
    img = Image.new("RGB", (width, height), color=(240, 240, 245))
    draw = ImageDraw.Draw(img)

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

    img = create_sample_image(sample_file)
    secret_key = "SkillCraftKey2026"
    encryptor = PixelEncryptor(key=secret_key)

    methods = ["xor", "swap", "math", "all"]

    print("\n--- Running Encryption & Decryption Demo ---")
    for method in methods:
        enc_file = os.path.join(script_dir, f"sample_encrypted_{method}.png")
        dec_file = os.path.join(script_dir, f"sample_decrypted_{method}.png")

        enc_img = encryptor.encrypt(img, method=method)
        save_image(enc_img, enc_file)

        dec_img = encryptor.decrypt(enc_img, method=method)
        save_image(dec_img, dec_file)

        if hasattr(img, 'get_flattened_data'):
            is_exact = list(img.get_flattened_data()) == list(dec_img.get_flattened_data())
        else:
            is_exact = list(img.getdata()) == list(dec_img.getdata())
            
        status = "PASSED (100% Bit Match)" if is_exact else "FAILED"
        print(f"[{status}] Method: '{method.upper()}' | Encrypted: {os.path.basename(enc_file)}")

    print("\nDemo execution complete!")


if __name__ == "__main__":
    run_demo()
