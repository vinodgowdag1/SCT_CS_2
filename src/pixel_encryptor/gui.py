import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
from .utils import load_image, save_image
from .core import PixelEncryptor


class ImageEncryptorGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Image Encryption Tool - SkillCraft Task 02")
        self.root.geometry("680x520")
        self.root.minsize(600, 480)

        self.input_file_path = ""
        self.output_file_path = ""

        self._create_widgets()

    def _create_widgets(self):
        # Header title
        header_frame = ttk.Frame(self.root, padding=10)
        header_frame.pack(fill=tk.X)

        title_lbl = ttk.Label(
            header_frame,
            text="Pixel Image Encryption & Decryption",
            font=("Helvetica", 16, "bold")
        )
        title_lbl.pack(anchor=tk.W)

        subtitle_lbl = ttk.Label(
            header_frame,
            text="Pixel Manipulation Tool (XOR Cipher, Shuffling & Modulo Math)",
            font=("Helvetica", 9, "italic")
        )
        subtitle_lbl.pack(anchor=tk.W)

        ttk.Separator(self.root, orient=tk.HORIZONTAL).pack(fill=tk.X, px=10, py=5)

        # File Selection Frame
        file_frame = ttk.LabelFrame(self.root, text=" 1. Select Input & Output Images ", padding=10)
        file_frame.pack(fill=tk.X, padx=15, pady=8)

        # Input file
        ttk.Label(file_frame, text="Input Image:").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.input_entry = ttk.Entry(file_frame, width=45)
        self.input_entry.grid(row=0, column=1, padx=5, pady=3)
        ttk.Button(file_frame, text="Browse...", command=self.browse_input).grid(row=0, column=2, padx=5, pady=3)

        # Output file
        ttk.Label(file_frame, text="Save Output As:").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.output_entry = ttk.Entry(file_frame, width=45)
        self.output_entry.grid(row=1, column=1, padx=5, pady=3)
        ttk.Button(file_frame, text="Save As...", command=self.browse_output).grid(row=1, column=2, padx=5, pady=3)

        # Settings Frame
        settings_frame = ttk.LabelFrame(self.root, text=" 2. Encryption Settings ", padding=10)
        settings_frame.pack(fill=tk.X, padx=15, pady=8)

        # Key entry
        ttk.Label(settings_frame, text="Secret Key / Password:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.key_entry = ttk.Entry(settings_frame, width=30, show="*")
        self.key_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        
        # Show key checkbox
        self.show_key_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            settings_frame, text="Show Key", variable=self.show_key_var, command=self.toggle_key_visibility
        ).grid(row=0, column=2, sticky=tk.W, padx=5)

        # Method dropdown
        ttk.Label(settings_frame, text="Manipulation Algorithm:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.method_var = tk.StringVar(value="xor")
        method_cb = ttk.Combobox(
            settings_frame,
            textvariable=self.method_var,
            values=["xor", "swap", "math", "all"],
            state="readonly",
            width=28
        )
        method_cb.grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)

        # Action Buttons Frame
        action_frame = ttk.Frame(self.root, padding=10)
        action_frame.pack(fill=tk.X, padx=15, pady=10)

        encrypt_btn = ttk.Button(action_frame, text="🔒 Encrypt Image", command=lambda: self.process_image(mode="encrypt"))
        encrypt_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)

        decrypt_btn = ttk.Button(action_frame, text="🔓 Decrypt Image", command=lambda: self.process_image(mode="decrypt"))
        decrypt_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=5)

        # Status Bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W, padding=5)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def browse_input(self):
        filename = filedialog.askopenfilename(
            title="Select Image to Encrypt/Decrypt",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.tiff"), ("All Files", "*.*")]
        )
        if filename:
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, filename)
            # Default output suggestion
            dirname, basename = os.path.split(filename)
            name, ext = os.path.splitext(basename)
            suggested = os.path.join(dirname, f"{name}_processed.png")
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, suggested)

    def browse_output(self):
        filename = filedialog.asksaveasfilename(
            title="Select Output Destination",
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("BMP Image", "*.bmp"), ("JPEG Image", "*.jpg")]
        )
        if filename:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, filename)

    def toggle_key_visibility(self):
        if self.show_key_var.get():
            self.key_entry.config(show="")
        else:
            self.key_entry.config(show="*")

    def process_image(self, mode: str):
        input_path = self.input_entry.get().strip()
        output_path = self.output_entry.get().strip()
        key = self.key_entry.get().strip()
        method = self.method_var.get()

        if not input_path or not os.path.exists(input_path):
            messagebox.showerror("Error", "Please select a valid input image file.")
            return
        if not output_path:
            messagebox.showerror("Error", "Please specify an output save path.")
            return
        if not key:
            messagebox.showerror("Error", "Please enter a secret key/password.")
            return

        try:
            self.status_var.set(f"Processing... Running {mode} ({method})...")
            self.root.update_idletasks()

            img = load_image(input_path)
            encryptor = PixelEncryptor(key=key)

            if mode == "encrypt":
                res_img = encryptor.encrypt(img, method=method)
            else:
                res_img = encryptor.decrypt(img, method=method)

            save_image(res_img, output_path)

            self.status_var.set(f"Success! Saved to '{os.path.basename(output_path)}'")
            messagebox.showinfo("Success", f"Image successfully {mode}ed!\nSaved to: {output_path}")

        except Exception as e:
            self.status_var.set("Error during processing.")
            messagebox.showerror("Processing Error", str(e))


def launch_gui():
    root = tk.Tk()
    app = ImageEncryptorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()
