# Pixel Image Encryption Tool

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

A lightweight Python utility for encrypting and decrypting images using pixel manipulation techniques. Supports bitwise XOR stream ciphers, key-seeded pixel position permutations (Fisher-Yates shuffling), and modular arithmetic operations.

Developed as part of **SkillCraft Technology** Cyber Security Internship (Task 02).

---

## 🌟 Features

- **Multiple Manipulation Algorithms**:
  - `xor`: Bitwise XOR operation using pseudo-random keystream derived from the secret key.
  - `swap`: Seed-based deterministic pixel position shuffling.
  - `math`: Modular pixel value transformation `(pixel ± shift) % 256`.
  - `all`: Chained sequence combining shuffling, arithmetic shift, and XOR ciphering.
- **Lossless & Reversible**: Decryption restores exact 100% bit-matched original image data.
- **Format & Mode Flexible**: Works with standard formats (`PNG`, `JPEG`, `BMP`, `TIFF`) and handles `RGB`, `RGBA` (preserves alpha channel), and Grayscale (`L`) images.
- **Multiple Interfaces**: Includes a POSIX Command-Line Interface (CLI), a Desktop GUI (Tkinter), and an interactive **GitHub Pages Client-Side & Localhost Web Application Dashboard**.

---

## 🚀 Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/image-encryption-tool.git
   cd image-encryption-tool
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 Usage

### 1. Web Application Interface

Launch the interactive local web server:
```bash
python main.py --web
```
Or open `index.html` directly in your browser / GitHub Pages site!

---

### 2. Command-Line Interface (CLI)

#### **Encrypt an Image**:
```bash
python main.py -i input.png -o encrypted.png -k "MySecretPassphrase" -m encrypt --method xor
```

#### **Decrypt an Image**:
```bash
python main.py -i encrypted.png -o decrypted.png -k "MySecretPassphrase" -m decrypt --method xor
```

---

### 3. Graphical User Interface (GUI)

To launch the desktop GUI application:
```bash
python main.py --gui
```

---

## 🧪 Testing & Verification

Run the automated test suite:
```bash
python test_encryptor.py
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
