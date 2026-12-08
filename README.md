# 2IC80 — Lab on Offensive Computer Security

A modular network security toolkit and interactive laboratory developed for the default project of the 2IC80 Lab on Offensive Computer Security course at Eindhoven University of Technology.

## Overview

The project consists of two independent subsystems:

- **Security toolkit:** Modular implementations of network security experiments.
- **Laboratory testbed:** A shared Docker-based environment for automated simulations, manual interaction and reproducible evaluation.

## Prerequisites

- [Git](https://git-scm.com/downloads)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) with Docker Compose V2
- Windows PowerShell

Python and other laboratory dependencies are installed inside the Docker images. No separate host Python installation is required for the laboratory simulation.

Ensure Docker Desktop is running before using the environment manager.

## Installation

Clone the repository:

```powershell
git clone https://github.com/sofiaconst/2IC80-Lab-on-Offensive-Project.git
cd 2IC80-Lab-on-Offensive-Project
```

Verify that Docker is available:

```powershell
docker --version
docker compose version
```

## Environment manager

The laboratory environment is managed through `lab.ps1`.

To view the available commands:

```powershell
.\lab.ps1 help
```

The environment manager provides functionality for building the laboratory, accessing its devices, starting simulated application workloads and shutting down the environment.

## Security modules

Each module provides its own documentation describing its purpose, configuration, experimental scenario and verification criteria.

| Module | Documentation |
|---|---|
| ARP Poisoning | [README](tools/arp_poisoning/README.md) |
| DNS Spoofing | In development |
| SSL Stripping | In development |

## Repository structure

```text
infrastructure/     Shared laboratory infrastructure
simulation/         Simulated application participants
tools/              Security tool implementations
results/            Generated experiment results
lab.ps1             Laboratory environment manager
```

## Intended use

This project is intended exclusively for authorised educational security experiments within controlled, isolated laboratory environments.