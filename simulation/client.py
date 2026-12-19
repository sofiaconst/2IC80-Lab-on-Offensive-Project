"""Simulated victim client for the ACME Employee Portal.

Replays a fixed request sequence so each lab attack has repeatable traffic.
One client, three targets chosen with --scenario:
    http   plain HTTP baseline (ARP poisoning)      -> 10.10.10.4
    https  starts HTTP, upgrades to HTTPS (SSL strip) -> 10.10.11.6
    dns    reached by name (DNS spoofing)           -> portal.lab.test
"""

from urllib.request import Request, build_opener, HTTPSHandler, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from time import sleep
from datetime import datetime
import argparse
import json
import ssl

# https starts with "http://" on purpose: the victim begins in plaintext and
# relies on the server's redirect to upgrade - the moment SSL stripping removes
SCENARIOS = {
    "http":  "http://10.10.10.4",
    "https": "http://10.10.11.6",
    "dns":   "http://portal.lab.test",
}

# Public certificate of the lab Root CA; used to verify the server's identity
LAB_CA = "/lab-ca/root.crt"

conversation = [
    ("GET", "/", None),
    ("POST", "/login", {"action": "demo_login", "username": "alex", "password": "Alex1sAwesome!"}),
    ("GET", "/profile", None),
    ("GET", "/payroll", None),
    ("GET", "/documents", None),
    ("POST", "/logout", None),
]


def build_ssl_context():
    """Trust rules for HTTPS: accept the server only if its certificate chains to
    the lab Root CA. This is why a MITM cannot impersonate HTTPS."""
    try:
        return ssl.create_default_context(cafile=LAB_CA)
    except FileNotFoundError:
        return ssl.create_default_context()  # CA is also in the system trust store


class KeepMethodRedirectHandler(HTTPRedirectHandler):
    """Follow 307/308 redirects for POST too (Python refuses by default), so the
    victim upgrades to HTTPS on login like a real browser would."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if code in (307, 308):
            return Request(
                newurl,
                data=req.data,
                headers=dict(req.header_items()),
                method=req.get_method(),
                origin_req_host=req.origin_req_host,
                unverifiable=True,
            )
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def build_http_opener(ssl_context):
    """HTTP client that verifies certificates and follows HTTP->HTTPS upgrades."""
    return build_opener(HTTPSHandler(context=ssl_context), KeepMethodRedirectHandler)


def send_request(base_url, method, endpoint, payload, opener):
    url = base_url + endpoint
    data = json.dumps(payload).encode() if payload is not None else None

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
        with opener.open(request, timeout=5) as response:
            body = response.read().decode()

            # Where we actually ended up after redirects reveals whether the
            # HTTPS upgrade survived (HTTPS) or was stripped away (HTTP)
            scheme = response.geturl().split(":", 1)[0].upper()
            lock = "SECURE (encrypted)" if scheme == "HTTPS" else "INSECURE (plaintext!)"
            print(f"[CHANNEL] {scheme} -> {lock}")

            print(f"[RESPONSE] HTTP {response.status}")
            print(f"[BODY] {body}")

    except HTTPError as error:
        print(f"[ERROR] HTTP {error.code}")
    except URLError as error:
        # Where a failed certificate check surfaces
        print(f"[ERROR] {error.reason}")
    except TimeoutError:
        print("[ERROR] Request timed out")


def parse_args():
    parser = argparse.ArgumentParser(description="ACME Employee Portal demo client")
    parser.add_argument(
        "--scenario", choices=SCENARIOS.keys(), default="http",
        help="Which lab scenario to run (default: http)",
    )
    parser.add_argument(
        "--interval", type=int, default=15,
        help="Seconds to wait between requests (default: 15)",
    )
    parser.add_argument(
        "--once", action="store_true",
        help="Run the conversation once instead of looping",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    base_url = SCENARIOS[args.scenario]
    opener = build_http_opener(build_ssl_context())

    print("ACME Employee Portal - Demo Client")
    print(f"Scenario: {args.scenario}  ->  {base_url}")
    print(f"Request interval: {args.interval}s")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            for method, endpoint, payload in conversation:
                send_request(base_url, method, endpoint, payload, opener)
                sleep(args.interval)
            if args.once:
                break
    except KeyboardInterrupt:
        print("\nConversation stopped.")


if __name__ == "__main__":
    main()
