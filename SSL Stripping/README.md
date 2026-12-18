# SSL Stripping Setup

This document describes the environment prerequisites for the SSL stripping attack.

## Topology

| Device | Address | Network |
|---|---|---|
| Attacker | `10.10.10.2` | Internal |
| Victim | `10.10.10.3` | Internal |
| Gateway | `10.10.10.4` / `10.10.11.4` | Connects both networks |
| SSL Server | `10.10.11.6` | External |

The victim reaches the SSL Server through the gateway. The victim client needs to start with HTTP at `10.10.11.6`; the server redirects requests to HTTPS on port 443.

## Start the environment

From the repository root, build and start the containers:

```powershell
.\lab.ps1 build
```

Compose creates the lab root CA, signs a server certificate, and installs the public root certificate into the victim and attacker system trust stores. The CA private key is mounted only in the SSL Server container. The HTTPS server needs to be started through:

```powershell
docker exec -it ssl-server python3 -u /app/simulation/ssl_server.py
```

## Certificates

`infrastructure/ssl/generate-certificate.sh` creates the lab root CA if it does not already exist, then generates and signs a new SSL Server certificate. The named Compose volumes `ssl-ca-private` and `ssl-ca-public` preserve the CA across container recreation. The server certificate is regenerated when the SSL Server container starts.

To remove the CA and create a fresh one on the next build:

```powershell
docker compose -f infrastructure/docker-compose.yml down -v
.\lab.ps1 build
```
