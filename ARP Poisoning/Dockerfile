# Base image for every node in the ARP-poisoning lab (attacker, victim, gateway).
FROM python:3.12-slim

# Network tooling used to observe the attack from inside the containers:
#   iproute2        -> `ip` (addresses, neigh table)
#   net-tools       -> `arp -a` (inspect the ARP cache)
#   tcpdump         -> watch traffic before/after poisoning
#   iputils-ping    -> generate traffic between victim and gateway
#   curl            -> victim fetches the gateway's HTTP endpoint
# libpcap is what Scapy uses to send/receive raw frames.
RUN apt-get update && apt-get install -y --no-install-recommends \
        iproute2 \
        net-tools \
        tcpdump \
        iputils-ping \
        curl \
        libpcap0.8 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Ship the attack script into the image.
COPY poison.py .
COPY client.py .
COPY server.py .
COPY poisoner.py .
COPY sniffer.py .
COPY orchestrator.py .
COPY attacker/ ./attacker/

# No default action: each container is kept alive by compose so we can
# exec into it and drive the lab by hand.
CMD ["sleep", "infinity"]
