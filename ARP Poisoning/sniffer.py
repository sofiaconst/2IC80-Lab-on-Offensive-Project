from scapy.all import AsyncSniffer, Raw, conf
from scapy.utils import PcapWriter

class TrafficSniffer:
    def __init__(self, client_ip, server_ip, output_path="/data/capture.pcap", iface=None):
        self.iface = iface or conf.iface
        self.filter = f"tcp and host {client_ip} and host {server_ip}"
        self.writer = PcapWriter(output_path, append=True, sync=True)
        self.sniffer = AsyncSniffer(
            iface=self.iface,
            filter=self.filter,
            prn=self._process_packet,
            store=False
        )

    def _process_packet(self, pkt):
        self.writer.write(pkt)
        if pkt.haslayer(Raw):
            payload = pkt[Raw].load.decode(errors="ignore")
            if any(m in payload for m in ("GET ", "POST ", "HTTP/")):
                print(f"\n[HTTP INTERCEPTED]\n{payload.strip()}\n")

    def start(self):
        self.sniffer.start()

    def stop(self):
        self.sniffer.stop()
        self.writer.close()
