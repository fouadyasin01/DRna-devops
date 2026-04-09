#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import random

class HealthHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Suppress logs

    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "status": "ok",
                "service": "medicare-api",
                "version": "2.1.0",
                "uptime_seconds": random.randint(1000, 50000),
                "checks": {
                    "database": "healthy",
                    "cache": "healthy",
                    "external_api": "healthy"
                }
            }
            self.wfile.write(json.dumps(response).encode())

        elif self.path == '/metrics':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "requests_total": random.randint(10000, 50000),
                "requests_per_second": round(random.uniform(10.5, 45.2), 2),
                "error_rate": round(random.uniform(0.1, 2.5), 2),
                "avg_response_ms": random.randint(50, 200),
                "active_connections": random.randint(10, 100)
            }
            self.wfile.write(json.dumps(response).encode())

        elif self.path == '/patients':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "patients": [
                    {"mrn": "MRN-001234", "name": "John Doe", "status": "active"},
                    {"mrn": "MRN-001235", "name": "Jane Smith", "status": "active"},
                    {"mrn": "MRN-001236", "name": "Bob Johnson", "status": "discharged"}
                ],
                "total": 3
            }
            self.wfile.write(json.dumps(response).encode())

        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Not found"}).encode())

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8080), HealthHandler)
    print("Medicare API running on port 8080")
    server.serve_forever()
