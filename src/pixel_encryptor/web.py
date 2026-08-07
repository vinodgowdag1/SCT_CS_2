import io
import os
import json
import base64
import sys
import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
from PIL import Image

from .core import PixelEncryptor
from .utils import load_image, save_image


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pixel Image Encryption Tool - SkillCraft Task 02</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #0a0c10;
            --bg-card: rgba(22, 27, 34, 0.75);
            --bg-input: #161b22;
            --border-color: rgba(255, 255, 255, 0.1);
            --accent-purple: #8b5cf6;
            --accent-blue: #3b82f6;
            --accent-cyan: #06b6d4;
            --accent-green: #10b981;
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --radius-lg: 16px;
            --radius-md: 10px;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--bg-primary);
            background-image: 
                radial-gradient(at 0% 0%, rgba(139, 92, 246, 0.15) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(59, 130, 246, 0.15) 0px, transparent 50%);
            color: var(--text-primary);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }

        header {
            border-bottom: 1px solid var(--border-color);
            background: rgba(10, 12, 16, 0.8);
            backdrop-filter: blur(12px);
            padding: 18px 32px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .logo-group {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .logo-icon {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: linear-gradient(135deg, var(--accent-purple), var(--accent-blue));
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            box-shadow: 0 4px 12px rgba(139, 92, 246, 0.3);
        }

        .logo-title {
            font-size: 1.25rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            background: linear-gradient(135deg, #ffffff, #9ca3af);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .logo-subtitle {
            font-size: 0.75rem;
            color: var(--accent-cyan);
            font-weight: 500;
            letter-spacing: 0.05em;
            text-transform: uppercase;
        }

        .status-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(16, 185, 129, 0.1);
            border: 1px solid rgba(16, 185, 129, 0.2);
            color: var(--accent-green);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 500;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background-color: var(--accent-green);
            box-shadow: 0 0 8px var(--accent-green);
        }

        main {
            max-width: 1200px;
            width: 100%;
            margin: 0 auto;
            padding: 32px 24px;
            flex: 1;
            display: grid;
            grid-template-columns: 360px 1fr;
            gap: 28px;
        }

        @media (max-width: 900px) {
            main {
                grid-template-columns: 1fr;
            }
        }

        .card {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-lg);
            padding: 24px;
            backdrop-filter: blur(16px);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        }

        .card-title {
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
            color: #ffffff;
        }

        .card-title span {
            color: var(--accent-purple);
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            font-size: 0.85rem;
            font-weight: 500;
            color: var(--text-secondary);
            margin-bottom: 8px;
        }

        .input-control {
            width: 100%;
            padding: 12px 14px;
            background: var(--bg-input);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            color: var(--text-primary);
            font-family: inherit;
            font-size: 0.95rem;
            transition: all 0.2s ease;
        }

        .input-control:focus {
            outline: none;
            border-color: var(--accent-purple);
            box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.2);
        }

        .segmented-control {
            display: grid;
            grid-template-columns: 1fr 1fr;
            background: var(--bg-input);
            padding: 4px;
            border-radius: var(--radius-md);
            border: 1px solid var(--border-color);
            gap: 4px;
        }

        .segmented-btn {
            background: transparent;
            border: none;
            color: var(--text-secondary);
            padding: 10px;
            border-radius: 6px;
            font-weight: 600;
            font-size: 0.9rem;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .segmented-btn.active {
            background: linear-gradient(135deg, var(--accent-purple), var(--accent-blue));
            color: #ffffff;
            box-shadow: 0 2px 8px rgba(139, 92, 246, 0.4);
        }

        .btn-submit {
            width: 100%;
            padding: 14px;
            border: none;
            border-radius: var(--radius-md);
            background: linear-gradient(135deg, var(--accent-purple), var(--accent-blue));
            color: #ffffff;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            margin-top: 10px;
            box-shadow: 0 4px 14px rgba(139, 92, 246, 0.3);
        }

        .btn-submit:hover {
            opacity: 0.95;
            transform: translateY(-1px);
        }

        .btn-submit:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        /* Preview Display Area */
        .preview-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            min-height: 420px;
        }

        @media (max-width: 650px) {
            .preview-grid {
                grid-template-columns: 1fr;
            }
        }

        .preview-box {
            background: rgba(15, 20, 28, 0.8);
            border: 2px dashed var(--border-color);
            border-radius: var(--radius-lg);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 20px;
            position: relative;
            overflow: hidden;
            transition: border-color 0.2s ease;
        }

        .preview-box.drag-over {
            border-color: var(--accent-purple);
            background: rgba(139, 92, 246, 0.05);
        }

        .preview-label {
            position: absolute;
            top: 12px;
            left: 14px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            background: rgba(0, 0, 0, 0.6);
            padding: 4px 10px;
            border-radius: 20px;
            color: var(--text-secondary);
            backdrop-filter: blur(4px);
            z-index: 10;
        }

        .preview-img {
            max-width: 100%;
            max-height: 320px;
            object-fit: contain;
            border-radius: 8px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
        }

        .placeholder-text {
            text-align: center;
            color: var(--text-secondary);
            font-size: 0.9rem;
        }

        .upload-icon {
            font-size: 36px;
            margin-bottom: 12px;
            color: var(--accent-purple);
        }

        .file-input-hidden {
            display: none;
        }

        .btn-download {
            position: absolute;
            bottom: 14px;
            right: 14px;
            background: rgba(16, 185, 129, 0.9);
            color: #ffffff;
            border: none;
            padding: 8px 16px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 0.85rem;
            cursor: pointer;
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 6px;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
            transition: all 0.2s ease;
        }

        .btn-download:hover {
            background: var(--accent-green);
            transform: translateY(-1px);
        }

        footer {
            text-align: center;
            padding: 20px;
            font-size: 0.85rem;
            color: var(--text-secondary);
            border-top: 1px solid var(--border-color);
            margin-top: auto;
        }
    </style>
</head>
<body>

    <header>
        <div class="logo-group">
            <div class="logo-icon">🔐</div>
            <div>
                <div class="logo-title">Pixel Encryption Tool</div>
                <div class="logo-subtitle">SkillCraft Task 02 • Localhost Engine</div>
            </div>
        </div>
        <div class="status-badge">
            <div class="status-dot"></div>
            Local Server Active
        </div>
    </header>

    <main>
        <!-- Controls Panel -->
        <section class="card">
            <div class="card-title"><span>⚙️</span> Controls & Key</div>

            <form id="encryptForm" onsubmit="handleProcess(event)">
                <div class="form-group">
                    <label>Operation Mode</label>
                    <div class="segmented-control">
                        <button type="button" class="segmented-btn active" id="btnEncrypt" onclick="setMode('encrypt')">🔒 Encrypt</button>
                        <button type="button" class="segmented-btn" id="btnDecrypt" onclick="setMode('decrypt')">🔓 Decrypt</button>
                    </div>
                </div>

                <div class="form-group">
                    <label for="secretKey">Secret Key / Password</label>
                    <input type="password" id="secretKey" class="input-control" placeholder="Enter encryption key..." required>
                </div>

                <div class="form-group">
                    <label for="algorithm">Manipulation Algorithm</label>
                    <select id="algorithm" class="input-control">
                        <option value="xor">XOR Bitwise Cipher (Stream)</option>
                        <option value="swap">Pixel Position Shuffling (Fisher-Yates)</option>
                        <option value="math">Modular Arithmetic ((p ± k) % 256)</option>
                        <option value="all">All Combined (Swap → Math → XOR)</option>
                    </select>
                </div>

                <button type="submit" id="submitBtn" class="btn-submit" disabled>
                    ⚡ Process Image
                </button>
            </form>
        </section>

        <!-- Image Display Area -->
        <section class="card">
            <div class="card-title"><span>🖼️</span> Live Image Workspace</div>
            
            <div class="preview-grid">
                <!-- Original Image Box -->
                <div class="preview-box" id="dropZone" onclick="document.getElementById('fileInput').click()">
                    <div class="preview-label">Original Image</div>
                    <div id="uploadPlaceholder" class="placeholder-text">
                        <div class="upload-icon">📁</div>
                        <strong>Click or Drag & Drop</strong>
                        <div>Supports PNG, JPG, BMP, TIFF</div>
                    </div>
                    <img id="originalImg" class="preview-img" style="display: none;" alt="Original">
                    <input type="file" id="fileInput" class="file-input-hidden" accept="image/*" onchange="handleFileSelect(event)">
                </div>

                <!-- Processed Image Box -->
                <div class="preview-box" id="resultBox">
                    <div class="preview-label">Processed Output</div>
                    <div id="resultPlaceholder" class="placeholder-text">
                        <div class="upload-icon" style="color: var(--text-secondary);">⚡</div>
                        <div>Output image will render here after processing</div>
                    </div>
                    <img id="resultImg" class="preview-img" style="display: none;" alt="Result">
                    <a id="downloadBtn" class="btn-download" style="display: none;" download="processed_image.png">
                        ⬇️ Download
                    </a>
                </div>
            </div>
        </section>
    </main>

    <footer>
        Pixel Image Encryption Tool • SkillCraft Technology Internship Project • Running on Localhost
    </footer>

    <script>
        let currentMode = 'encrypt';
        let originalBase64 = null;

        function setMode(mode) {
            currentMode = mode;
            document.getElementById('btnEncrypt').classList.toggle('active', mode === 'encrypt');
            document.getElementById('btnDecrypt').classList.toggle('active', mode === 'decrypt');
            document.getElementById('submitBtn').innerText = mode === 'encrypt' ? '🔒 Encrypt Image' : '🔓 Decrypt Image';
        }

        function handleFileSelect(evt) {
            const file = evt.target.files[0];
            if (!file) return;

            const reader = new FileReader();
            reader.onload = function(e) {
                originalBase64 = e.target.result;
                const origImg = document.getElementById('originalImg');
                origImg.src = originalBase64;
                origImg.style.display = 'block';
                document.getElementById('uploadPlaceholder').style.display = 'none';
                document.getElementById('submitBtn').disabled = false;
            };
            reader.readAsDataURL(file);
        }

        // Drag and drop handlers
        const dropZone = document.getElementById('dropZone');
        ['dragenter', 'dragover'].forEach(name => {
            dropZone.addEventListener(name, (e) => { e.preventDefault(); dropZone.classList.add('drag-over'); }, false);
        });
        ['dragleave', 'drop'].forEach(name => {
            dropZone.addEventListener(name, (e) => { e.preventDefault(); dropZone.classList.remove('drag-over'); }, false);
        });
        dropZone.addEventListener('drop', (e) => {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files.length > 0) {
                document.getElementById('fileInput').files = files;
                handleFileSelect({ target: { files: files } });
            }
        });

        async function handleProcess(e) {
            e.preventDefault();
            if (!originalBase64) return;

            const key = document.getElementById('secretKey').value;
            const algorithm = document.getElementById('algorithm').value;
            const submitBtn = document.getElementById('submitBtn');

            submitBtn.disabled = true;
            submitBtn.innerText = '⌛ Processing Pixel Matrix...';

            try {
                const response = await fetch('/api/process', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        image: originalBase64,
                        key: key,
                        mode: currentMode,
                        method: algorithm
                    })
                });

                const data = await response.json();
                if (data.status === 'success') {
                    const resultImg = document.getElementById('resultImg');
                    resultImg.src = data.image;
                    resultImg.style.display = 'block';
                    document.getElementById('resultPlaceholder').style.display = 'none';

                    const downloadBtn = document.getElementById('downloadBtn');
                    downloadBtn.href = data.image;
                    downloadBtn.download = `${currentMode}ed_${algorithm}.png`;
                    downloadBtn.style.display = 'flex';
                } else {
                    alert('Error processing image: ' + data.message);
                }
            } catch (err) {
                alert('Connection error: ' + err.message);
            } finally {
                submitBtn.disabled = false;
                setMode(currentMode);
            }
        }
    </script>
</body>
</html>
"""


class LocalhostRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        """Suppress noisy default request logs for clean terminal output."""
        print(f"[{self.log_date_time_string()}] {format % args}")

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode("utf-8"))
        else:
            self.send_error(404, "File Not Found")

    def do_POST(self):
        if self.path == "/api/process":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)

            try:
                data = json.loads(body.decode("utf-8"))
                image_data_uri = data.get("image", "")
                key = data.get("key", "")
                mode = data.get("mode", "encrypt")
                method = data.get("method", "xor")

                # Parse base64 data URI header
                if "," in image_data_uri:
                    header, base64_str = image_data_uri.split(",", 1)
                else:
                    base64_str = image_data_uri

                image_bytes = base64.b64decode(base64_str)
                input_img = Image.open(io.BytesIO(image_bytes))

                encryptor = PixelEncryptor(key=key)

                if mode == "encrypt":
                    res_img = encryptor.encrypt(input_img, method=method)
                else:
                    res_img = encryptor.decrypt(input_img, method=method)

                # Output to PNG byte stream
                output_buffer = io.BytesIO()
                res_img.save(output_buffer, format="PNG")
                output_b64 = base64.b64encode(output_buffer.getvalue()).decode("utf-8")
                res_data_uri = f"data:image/png;base64,{output_b64}"

                response_payload = {
                    "status": "success",
                    "image": res_data_uri,
                    "mode": mode,
                    "method": method
                }

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(response_payload).encode("utf-8"))

            except Exception as err:
                err_payload = {"status": "error", "message": str(err)}
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(err_payload).encode("utf-8"))
        else:
            self.send_error(404, "Endpoint Not Found")


def run_localhost_server(port: int = 5000, open_browser: bool = True):
    server_address = ("127.0.0.1", port)
    try:
        httpd = HTTPServer(server_address, LocalhostRequestHandler)
    except OSError:
        # Fallback port if 5000 is occupied
        port = 8080
        server_address = ("127.0.0.1", port)
        httpd = HTTPServer(server_address, LocalhostRequestHandler)

    url = f"http://localhost:{port}"
    print(f"\n" + "="*50)
    print(f"🚀 Pixel Encryption Web Server running at: {url}")
    print(f"   Open your browser to interactively encrypt/decrypt images.")
    print(f"   Press Ctrl+C to stop the server.")
    print("="*50 + "\n")

    if open_browser:
        webbrowser.open(url)

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[*] Stopping localhost server.")
        httpd.server_close()


if __name__ == "__main__":
    run_localhost_server()
