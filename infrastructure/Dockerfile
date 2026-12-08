# Base image for every node in the ARP-poisoning lab (attacker, victim, gateway).
FROM python:3.12-slim

# Network tooling used to observe the attack from inside the containers:
#   iproute2        -> `ip` (addresses, neigh table)
#   net-tools       -> `arp -a` (inspect the ARP cache)
#   tcpdump         -> watch traffic before/after poisoning
#   iputils-ping    -> generate traffic between victim and gateway
#   curl            -> victim fetches the gateway's HTTP endpoint
#   unbound         -> Allows the creation and configuration of two DNS servers
# libpcap is what Scapy uses to send/receive raw frames.
RUN apt-get update && apt-get install -y --no-install-recommends \
        iproute2 \
        net-tools \
        tcpdump \
        iputils-ping \
        curl \
        libpcap0.8 \
        unbound \
    && rm -rf /var/lib/apt/lists/*

# Create the DNS configuration files in /DNS
# Configure the simulated DNS services.
COPY infrastructure/dns/resolver.conf /DNS/resolver.conf
COPY infrastructure/dns/upstream.conf /DNS/upstream.conf

WORKDIR /app

COPY infrastructure/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Ship the attack script into the image.
# COPY ["ARP Poisoning/*.py", "/app/"]
# COPY ["ARP Poisoning/*.py", "/app/"]
# COPY ["ARP Poisoning/arp_poisoning*.py", "/app/"]
# COPY ["ARP Poisoning/simulation*.py", "/app/"]
# Include the shared client/server simulation.
COPY simulation/ ./simulation/
COPY ["../DNS Spoofing/*.py", "/app/"]
COPY ["SSL Stripping/*.py", "/app/"]

# No default action: each container is kept alive by compose so we can
# exec into it and drive the lab by hand.
CMD ["sleep", "infinity"]
