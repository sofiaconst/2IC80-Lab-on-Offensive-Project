from pathlib import Path
from datetime import datetime
import json

class LootStore:
    def __init__(self, base_dir="/data/loot"):
        self.started_at = datetime.now().astimezone()
        campaign_id = self.started_at.strftime("%Y-%m-%d_%H-%M-%S_%f")

        self.directory = Path(base_dir) / campaign_id
        self.directory.mkdir(parents=True, exist_ok=False)

        self.log_path = self.directory / "attack.log"
        self.loot_path = self.directory / "loot.json"
        self.pcap_path = self.directory / "traffic.pcap"

        self.state = {
            "campaign_id": campaign_id,
            "started_at": self.started_at.isoformat(),
            "status": "active",
            "targets": {},
            "captured_requests": []
        }

        self.log(f"Campaign initialized -> {self.directory}")
        self._save()

    def log(self, message, level="*"):
        ts = datetime.now().astimezone().strftime("%H:%M:%S")
        line = f"[{ts}] [{level}] {message}"
        print(line, flush=True)
        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(line + "\n")

    def register_targets(self, client_ip, client_mac, server_ip, server_mac, attacker_mac):
        self.state["targets"] = {
            "victim_client": {"ip": client_ip, "mac": client_mac},
            "victim_server": {"ip": server_ip, "mac": server_mac},
            "attacker_mac": attacker_mac
        }
        self.log(f"Targets acquired: {client_ip} ({client_mac}) <--> {server_ip} ({server_mac})", "+")
        self._save()

    def record_http(self, src_ip, dst_ip, request_line, headers, body):
        # Attempt to parse JSON body so loot.json is cleanly readable
        parsed_body = body
        try:
            parsed_body = json.loads(body)
        except (json.JSONDecodeError, TypeError):
            pass

        entry = {
            "timestamp": datetime.now().astimezone().isoformat(),
            "src": src_ip,
            "dst": dst_ip,
            "request_line": request_line,
            "headers": headers,
            "body": parsed_body
        }
        self.state["captured_requests"].append(entry)
        self.log(f"Captured {request_line} ({src_ip} -> {dst_ip}) | Body: {parsed_body}", "+")
        self._save()

    def _save(self):
        with self.loot_path.open("w", encoding="utf-8") as f:
            json.dump(self.state, f, indent=4)

    def close(self):
        self.state["ended_at"] = datetime.now().astimezone().isoformat()
        self.state["status"] = "terminated"
        self._save()
        self.log("Campaign closed and loot persisted.", "!")
