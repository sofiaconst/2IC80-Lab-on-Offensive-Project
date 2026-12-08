# ARP Poisoning

## 1. Overview

This module demonstrates ARP cache poisoning and its implications for the confidentiality of network communication within a controlled laboratory.

The implementation provides automated ARP poisoning, packet observation, persistent experimental records and packet forwarding.

Two interaction modes are supported:

- **Automated:** A predefined client–server conversation generates repeatable application traffic.
- **Interactive:** The user controls the client directly and generates their own application requests.

Both modes use the same laboratory topology.

## 2. Topology

The experiment involves three primary devices within the shared laboratory environment.

| Device | Container | IP address | Responsibility |
|---|---|---|---|
| Attacker | attacker | 10.10.10.2 | Security experiment |
| Victim | victim | 10.10.10.3 | HTTP client |
| Gateway | gateway | 10.10.10.4 | HTTP server |

All three devices belong to the `10.10.10.0/24` laboratory subnet.

The additional DNS services are part of the universal topology but are not required for the basic HTTP simulation.

## 3. Preparation

Complete the installation requirements described in the [project README](../README.md).

From the repository root, build the laboratory:

```powershell
.\lab.ps1 build
```

Verify the container status:

```powershell
.\lab.ps1 status
```

Open the three primary device terminals:

```powershell
.\lab.ps1 terminals
```

Verify the identity and network configuration of each device:

```bash
hostname
ip -br addr
ip neigh show
```

Record the initial neighbour-table state for comparison with the experimental results.

The neighbour tables do not necessarily need to be completely empty, since normal Docker and network activity can create legitimate entries.

Ensure the environment is isolated before conducting the security experiment.

## 4. Automated scenario

The automated scenario simulates an employee accessing a fictional company portal.

The conversation consists of the following requests:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Access the portal |
| POST | /login | Simulated authentication |
| GET | /profile | Retrieve employee information |
| GET | /payroll | Retrieve fictional salary information |
| GET | /documents | Retrieve fictional internal documents |
| POST | /logout | End the simulated session |

All application data is fictional. Requests are separated by a 15-second interval, and the conversation repeats until stopped.

### Baseline verification

Start the HTTP server from the host:

```powershell
.\lab.ps1 server
```

Once the server is ready, start the automated client:

```powershell
.\lab.ps1 client
```

Verify that the client receives the expected HTTP responses and that the server receives the corresponding requests.

This establishes the normal behaviour of the simulation.

### Experimental evaluation

Use the team-approved ARP module procedure within the isolated laboratory.

Compare the experimental observations against the baseline, including:

- Changes to the neighbour tables.
- Packet observations reported by the tool.
- Continued client–server communication.
- Generation of persistent experimental records.

The operational module invocation will be documented following integration with the master security application.

## 5. Interactive scenario

The automated client can be stopped at any time using Ctrl+C.

The victim's interactive shell remains available, and the HTTP server continues running.

The assessor can now make manual application requests.

For example:

```bash
curl http://10.10.10.4/
curl http://10.10.10.4/profile
```

The current neighbour table can be inspected using:

```bash
ip neigh show
```

To resume the automated conversation:

```bash
python3 -u /app/simulation/client.py
```

No environment rebuild is required when switching between automated and manual interaction.

## 6. Results and verification

The experiment should demonstrate the following properties:

- The expected experimental observations are displayed in the terminal.
- Experimental records are saved to persistent storage.
- The intended recipient continues receiving application requests.
- The client continues receiving the expected application responses.
- Stored records remain available after the experiment terminates.

The current container-side output directory is:

```text
/data/loot/
```

The corresponding host directory is currently:

```text
ARP Poisoning/loot/
```

Generated records should remain local and should not be committed to the repository.

Successful HTTP communication demonstrates that communication is preserved for the tested workload. It does not, by itself, prove that all packets were forwarded correctly.

## 7. Teardown

Stop the running experiment and simulation processes using their documented termination procedures.

Return to the host PowerShell terminal and remove the laboratory containers:

```powershell
.\lab.ps1 down
```

Verify that the generated experimental records remain available on the host.

## Acknowledgements

Adapted from the original ARP poisoning laboratory runbook provided by Sofia, incorporating the shared laboratory architecture, automated simulation and persistent experimental records.