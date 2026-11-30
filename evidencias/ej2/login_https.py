import http.server, ssl

class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(n).decode()
        print(">>> El servidor ve:", body, " (pero en la RED va cifrado)")
        self.send_response(200); self.end_headers()
        self.wfile.write(b"Login recibido")
    def do_GET(self):
        self.send_response(200); self.end_headers()
        self.wfile.write(b"Servidor HTTPS OK")

ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain("server.crt", "server.key")
httpd = http.server.HTTPServer(("0.0.0.0", 443), H)
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
print("Servidor HTTPS escuchando en el puerto 443. Ctrl+C para parar.")
httpd.serve_forever()
