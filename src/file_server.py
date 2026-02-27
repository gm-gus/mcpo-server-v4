from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import time

BASE_DIR=Path("/app/MCPO/files").resolve()

class FileHandler(BaseHTTPRequestHandler):
    def do_GET(self):

        print("Received query")
        file_path = (BASE_DIR / self.path.lstrip("/")).resolve()
        
        # Cheching it exists
        if not file_path.exists():
            self.send_response(404)
            self.end_headers()
            return

        self.send_response(200)
        self.send_header("Content-type", "application/vnd.openxmlformats-officedocument.presentationml.presentation")
        self.send_header("Content-disposition", f'attachment; filename="presentation.pptx"')
        self.send_header("Content-Length", str(file_path.stat().st_size))
        self.end_headers()

        with open(file_path, "rb") as f:
            self.wfile.write(f.read())

def start_file_server():
    server = HTTPServer(("0.0.0.0", 8001), FileHandler)
    server.serve_forever()

Thread(target=start_file_server, daemon=True).start()
while True:
    time.sleep(1)
