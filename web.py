import io
import os
import json
import base64
import sys
import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
from PIL import Image
from core import PixelEncryptor


class LocalhostRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")

    def do_GET(self):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        index_file = os.path.join(script_dir, "index.html")

        if (self.path == "/" or self.path.startswith("/index.html")) and os.path.exists(index_file):
            with open(index_file, "r", encoding="utf-8") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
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
