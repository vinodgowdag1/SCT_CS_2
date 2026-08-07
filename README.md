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
- **Multiple Interfaces**: Includes a POSIX Command-Line Interface (CLI), a Desktop GUI (Tkinter), and an interactive **Localhost Web Application Dashboard** running at `http://localhost:5000`.

---

## 📁 Repository Structure

```
image-encryption-tool/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── setup.py
├── src/
│   └── pixel_encryptor/
│       ├── __init__.py
│       ├── core.py         # Core pixel encryption engine
│       ├── utils.py        # Image I/O & key hashing utilities
│       ├── cli.py          # Command-line interface parser
│       ├── gui.py          # Tkinter desktop GUI
│       └── web.py          # Localhost Web App & REST server
├── tests/
│   └── test_encryptor.py   # Unit test suite verifying reversibility
└── examples/
    └── generate_samples.py # Script to generate test patterns and run demo
```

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
   *Or install in editable mode:*
   ```bash
   pip install -e .
   ```

---

## 💻 Usage

### 1. Localhost Web Application (Browser Interface)

Run the local web server to use the tool interactively in your web browser:

```bash
python -m pixel_encryptor.web
```
*Or via CLI flag:*
```bash
python -m pixel_encryptor.cli --web
```
*Or if installed via `pip install -e .`:*
```bash
pixel-web
```
Once launched, open **`http://localhost:5000`** in your browser. Features include:
- Drag-and-drop image upload
- Live side-by-side original vs encrypted/decrypted output preview
- One-click image download

---

### 2. Command-Line Interface (CLI)

#### **Encrypt an Image** (using XOR cipher):
```bash
python -m pixel_encryptor.cli -i input.png -o encrypted.png -k "MySecretPassphrase" -m encrypt --method xor
```

#### **Decrypt an Image**:
```bash
python -m pixel_encryptor.cli -i encrypted.png -o decrypted.png -k "MySecretPassphrase" -m decrypt --method xor
```

#### **CLI Parameters**:
- `-i`, `--input`: Path to input image file (Required)
- `-o`, `--output`: Target path for output image file (Required)
- `-k`, `--key`: Secret key string or numeric seed (Required)
- `-m`, `--mode`: Operation mode (`encrypt` or `decrypt`, default: `encrypt`)
- `--method`: Algorithm selection (`xor`, `swap`, `math`, or `all`, default: `xor`)

---

### 2. Graphical User Interface (GUI)

To launch the desktop GUI application:
```bash
python -m pixel_encryptor.gui
```
*Or if installed via `pip install -e .`:*
```bash
pixel-gui
```

---

## 🧪 Testing & Verification

Run the automated test suite to verify bit-exact reversibility across all algorithms:

```bash
python -m unittest discover -s tests
```

To execute the demo script and generate sample visual outputs:

```bash
python examples/generate_samples.py
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
