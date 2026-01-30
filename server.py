"""
Simple HTTP server that serves both frontend and API endpoints
No external dependencies needed - uses only Python stdlib
"""
import json
import sys
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading

project_dir = Path(__file__).resolve().parent

class PlantDiseaseAPIHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        parsed_url = urlparse(self.path)
        
        # API endpoints
        if parsed_url.path == "/api/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode())
            return
        
        elif parsed_url.path == "/api/demo":
            demo_file = project_dir / "demo" / "output" / "demo_output.json"
            try:
                with open(demo_file) as f:
                    data = json.load(f)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
                return
            except FileNotFoundError:
                self.send_response(404)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"error": "Demo output not found"}).encode())
                return
        
        # Serve frontend files
        self.path = self.path.split('?')[0]  # Remove query string
        if self.path == "/" or self.path == "":
            self.path = "/frontend/index.html"
        
        # Security: prevent directory traversal
        full_path = (project_dir / self.path.lstrip("/")).resolve()
        if not str(full_path).startswith(str(project_dir)):
            self.send_error(403, "Access denied")
            return
        
        if full_path.is_file():
            try:
                with open(full_path, "rb") as f:
                    self.send_response(200)
                    # Set appropriate content type
                    if full_path.suffix == ".json":
                        self.send_header("Content-Type", "application/json")
                    elif full_path.suffix == ".html":
                        self.send_header("Content-Type", "text/html")
                    elif full_path.suffix == ".js":
                        self.send_header("Content-Type", "application/javascript")
                    elif full_path.suffix == ".css":
                        self.send_header("Content-Type", "text/css")
                    self.end_headers()
                    self.wfile.write(f.read())
                    return
            except Exception as e:
                self.send_error(500, str(e))
                return
        
        self.send_error(404, "File not found")

    def log_message(self, format, *args):
        """Custom logging"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def run_server(port=8080):
    os.chdir(project_dir)
    address = ("0.0.0.0", port)
    server = HTTPServer(address, PlantDiseaseAPIHandler)
    
    print("=" * 70)
    print("🌾 PLANT DISEASE EDGE-AI - LOCALHOST SERVER")
    print("=" * 70)
    print()
    print(f"✅ Server running on: http://localhost:{port}")
    print()
    print("📍 Access Points:")
    print(f"   • Dashboard:    http://localhost:{port}")
    print(f"   • API Health:   http://localhost:{port}/api/health")
    print(f"   • Demo Data:    http://localhost:{port}/api/demo")
    print()
    print("=" * 70)
    print("Press Ctrl+C to stop the server\n")
    sys.stdout.flush()
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✅ Server stopped.")
        server.shutdown()

if __name__ == "__main__":
    import os
    port = 8080
    run_server(port)
