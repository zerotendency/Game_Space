#!/usr/bin/env python3
import http.server
import socketserver
import json
import os
from urllib.parse import parse_qs, urlparse

class LogHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/write-log':
            self.handle_write_log()
        elif self.path == '/append-log':
            self.handle_append_log()
        else:
            self.send_error(404)
    
    def handle_write_log(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8'))
        
        filename = data['filename']
        content = data['content']
        
        # Ensure Logs directory exists
        os.makedirs('Logs', exist_ok=True)
        
        # Write to file
        with open(f'Logs/{filename}', 'w') as f:
            f.write(content)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps({'status': 'success'}).encode())
    
    def handle_append_log(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8'))
        
        filename = data['filename']
        content = data['content']
        
        # Ensure Logs directory exists
        os.makedirs('Logs', exist_ok=True)
        
        # Append to file
        with open(f'Logs/{filename}', 'a') as f:
            f.write(content)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps({'status': 'success'}).encode())
    
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

if __name__ == "__main__":
    PORT = 8021
    Handler = LogHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Server running on port {PORT}")
        print(f"Log files will be written to: {os.path.abspath('Logs')}")
        httpd.serve_forever() 