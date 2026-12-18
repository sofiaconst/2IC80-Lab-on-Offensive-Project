"""HTTPS version of the simulated ACME Employee Portal server."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import json
import ssl


HTTP_PORT = 80
HTTPS_PORT = 443
CERT_DIR = "/certs/ssl-server"

RESPONSES = {
    ("GET", "/"): {
        "message": "Welcome to ACME Employee Portal"
    },

    ("POST", "/login"): {
        "message": "Simulated authentication successful"
    },

    ("GET", "/profile"): {
        "employee_id": "DEMO-0042",
        "name": "Alex Smith",
        "department": "Engineering",
        "role": "Software Engineer"
    },

    ("GET", "/payroll"): {
        "employee_id": "DEMO-0042",
        "monthly_salary": 3450,
        "currency": "EUR",
        "classification": "Confidential - Fictional"
    },

    ("GET", "/documents"): {
        "document": "Project Atlas",
        "classification": "Internal Only",
        "content": "Fictional project release scheduled for March."
    },

    ("POST", "/logout"): {
        "message": "Simulated session ended"
    }
}


class HttpsRedirectHandler(BaseHTTPRequestHandler):
    def redirect_to_https(self):
        self.send_response(307)
        self.send_header(
            "Location",
            f"https://10.10.11.6{self.path}"
        )
        self.send_header("Content-Length", "0")
        self.end_headers()

    do_GET = redirect_to_https
    do_POST = redirect_to_https


class PortalHandler(BaseHTTPRequestHandler):
    def handle_request(self):
        # Consume any request body.
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length:
            self.rfile.read(content_length)

        response = RESPONSES.get((self.command, self.path))
        if response is None:
            self.send_json(404, {"error": "Endpoint not found"})
            return

        self.send_json(200, response)

    def send_json(self, status, response):
        body = json.dumps(response).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.handle_request()

    def do_POST(self):
        self.handle_request()


def main():
    tls_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    tls_context.load_cert_chain(
        f"{CERT_DIR}/server.crt",
        f"{CERT_DIR}/server.key"
    )

    http_server = ThreadingHTTPServer(
        ("0.0.0.0", HTTP_PORT),
        HttpsRedirectHandler
    )
    https_server = ThreadingHTTPServer(
        ("0.0.0.0", HTTPS_PORT),
        PortalHandler
    )
    https_server.socket = tls_context.wrap_socket(
        https_server.socket,
        server_side=True
    )

    Thread(target=http_server.serve_forever, daemon=True).start()
    print(
        "ACME Employee Portal - SSL Server",
        flush=True
    )
    try:
        https_server.serve_forever()
    except KeyboardInterrupt:
        print("\nSSL Server stopped.")
    finally:
        http_server.shutdown()
        https_server.server_close()
        http_server.server_close()


if __name__ == "__main__":
    main()
