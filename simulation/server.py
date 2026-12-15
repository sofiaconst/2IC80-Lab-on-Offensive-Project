from http.server import BaseHTTPRequestHandler, HTTPServer
import json


PORT = 80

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


class PortalHandler(BaseHTTPRequestHandler):

    def handle_request(self):
        # Consume any request body
        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        if content_length:
            self.rfile.read(content_length)

        # Select the hardcoded response
        key = (self.command, self.path)
        response = RESPONSES.get(key)

        if response is None:
            self.send_json(404, {
                "error": "Endpoint not found"
            })
            return

        self.send_json(200, response)

    def send_json(self, status, response):
        body = json.dumps(response).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json"
        )
        self.send_header(
            "Content-Length", str(len(body))
        )
        self.end_headers()

        self.wfile.write(body)

    def do_GET(self):
        self.handle_request()

    def do_POST(self):
        self.handle_request()


def main():
    server = HTTPServer(
        ("0.0.0.0", PORT),
        PortalHandler
    )

    print("ACME Employee Portal - Demo Server")
    print(f"Listening on port {PORT}")
    print("All employee data is fictional.")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server.server_close()


if __name__ == "__main__":
    main()