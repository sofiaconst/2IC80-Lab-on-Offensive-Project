from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from time import sleep
from datetime import datetime
import json

SERVER_URL = "http://website.lab.test"
INTERVAL = 15

conversation = [
    ("GET", "/", None),
    ("POST", "/login", {"action": "demo_login"}),
    ("GET", "/profile", None),
    ("GET", "/payroll", None),
    ("GET", "/documents", None),
    ("POST", "/logout", None),
]


def send_request(method, endpoint, payload=None):
    url = SERVER_URL + endpoint

    data = (
        json.dumps(payload).encode()
        if payload is not None
        else None
    )

    request = Request(
        url,
        data=data,
        method=method,
        headers={"Content-Type": "application/json"},
    )

    print(f"\n[{datetime.now():%H:%M:%S}]")
    print(f"[REQUEST] {method} {endpoint}")

    if payload is not None:
        print(f"[BODY] {payload}")

    try:
        with urlopen(request, timeout=5) as response:
            body = response.read().decode()

            print(f"[RESPONSE] HTTP {response.status}")
            print(f"[BODY] {body}")

    except HTTPError as error:
        print(f"[ERROR] HTTP {error.code}")

    except URLError as error:
        print(f"[ERROR] {error.reason}")

    except TimeoutError:
        print("[ERROR] Request timed out")


def main():
    print("ACME Employee Portal — Demo Client")
    print(f"Server: {SERVER_URL}")
    print(f"Request interval: {INTERVAL}s")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            for method, endpoint, payload in conversation:
                send_request(method, endpoint, payload)
                sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\nConversation stopped.")


if __name__ == "__main__":
    main()