import sys
import argparse
from .utils import load_image, save_image
from .core import PixelEncryptor


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Pixel-level Image Encryption Tool (SkillCraft CS Task 02)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  Encrypt image using XOR:
    pixel-encrypt -i photo.png -o encrypted.png -k MySecretKey -m encrypt --method xor

  Decrypt image using XOR:
    pixel-encrypt -i encrypted.png -o decrypted.png -k MySecretKey -m decrypt --method xor

  Encrypt using pixel swapping (position shuffling):
    pixel-encrypt -i input.jpg -o shuffled.png -k 12345 -m encrypt --method swap
"""
    )

    parser.add_argument(
        "-i", "--input", help="Path to input image file"
    )
    parser.add_argument(
        "-o", "--output", help="Path for output image file"
    )
    parser.add_argument(
        "-k", "--key", help="Secret key for encryption/decryption"
    )
    parser.add_argument(
        "-m", "--mode", choices=["encrypt", "decrypt"], default="encrypt",
        help="Operation mode: encrypt or decrypt (default: encrypt)"
    )
    parser.add_argument(
        "--method", choices=["xor", "swap", "math", "all"], default="xor",
        help="Manipulation technique: xor, swap, math, or all (default: xor)"
    )
    parser.add_argument(
        "-w", "--web", action="store_true",
        help="Launch interactive localhost Web App server"
    )

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.web:
        from .web import run_localhost_server
        run_localhost_server()
        return

    if not args.input or not args.output or not args.key:
        parser.error("The following arguments are required when not running in --web mode: -i/--input, -o/--output, -k/--key")

    try:
        print(f"[*] Loading image: '{args.input}'...")
        img = load_image(args.input)

        encryptor = PixelEncryptor(key=args.key)

        if args.mode == "encrypt":
            print(f"[*] Encrypting image using method '{args.method}'...")
            processed_img = encryptor.encrypt(img, method=args.method)
        else:
            print(f"[*] Decrypting image using method '{args.method}'...")
            processed_img = encryptor.decrypt(img, method=args.method)

        print(f"[*] Saving result to: '{args.output}'...")
        save_image(processed_img, args.output)
        print(f"[+] Success! Output saved to '{args.output}'")

    except Exception as err:
        print(f"[!] Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
