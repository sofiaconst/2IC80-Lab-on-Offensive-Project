\## DNS configuration



To configure the DNS servers the following changes were made.



We imported the unbound package in the Dockerfile, which is used to run DNS services



We created two DNS servers,

&#x09;dns-resolver, in the local subnet, with IP 10.10.10.5

&#x09;dns-external, in the external subnet, with IP 10.10.11.5



We added an external Subnet, called External, which can be reached through the gateway service (it has an interface in both subnets now)

&#x09;To use the gateway server as a router, you must set it as the intermediary in another servers routing table

&#x09;To do so, in any servers shell put this in (make the replaced IP the IP range of the other subnet):  ip route replace 10.10.10.0/24 via 10.10.11.4.



We then added two configuration files, one for each server, which are used to run the unbound service on each server at Docker startup.

&#x09;

&#x09;resolver.conf:

&#x09;	Allows responses from the other DNS server

&#x09;	Specifies not to use DNSSEC for the lab.test domain

&#x09;

&#x09;	Specified that when queries for the lab.test domain should go to the upstream server

&#x09;

&#x09;	Allows for shell commands to flush the cache and see the status of this server

&#x09;

&#x09;upstream.conf:

&#x09;	Allows responses from the other DNS server

&#x09;	Specifies that all domains ending in lab.test should map to the IP of the gateway.





To do DNS spoofing, you will likely need these commands:


Clear the cache on the DNS resolver (specifically, the cache of domains ending in .lab.test) (run from the dns-resolver shell):

unbound-control -c /DNS/unbound.conf flush\_zone lab.test.



To see the normal DNS pipeline working, from victim send (should return 10.10.10.4):

getent ahostsv4 dns-retest.lab.test.



DNS notes:

The only domains that work are those ending in .lab.test.



## Launching the lab

To stop the attacker from forwarding, we turn it off using the ATTACKER_IP_FORWARD variable before starting compose.

From the Docker directory, execute these commands:

```powershell
$env:ATTACKER_IP_FORWARD = "0"
docker compose up -d --build --force-recreate
```

At startup, the Gateway does not have a neighbor entry for the Resolver. Generate traffic from the Gateway to the Resolver through a ping to seed that entry:

```powershell
docker exec arp-gateway ping -c 1 10.10.10.5
```

Use three separate terminals - one for each entity: the attacker, the server (hosted on the attacker), and the client.

Attacker terminal:

```powershell
docker exec -it arp-attacker python3 /app/spoofing.py
```

Server terminal:

```powershell
docker exec -it arp-attacker python3 /app/server.py
```

Client terminal:

```powershell
docker exec dns-resolver unbound-control -c /DNS/resolver.conf flush_zone lab.test.
docker exec -it arp-victim python3 /app/client.py
```


We should observe successful communication between the Client and the Server hosted on the attacker.

Successful spoofing can also be observed through:

```powershell
docker exec arp-victim getent ahostsv4 website.lab.test
```

which should return the Attacker's IP address (10.10.10.2) instead of the Gateway's IP address (10.10.10.4), to which the Victim wanted to connect.

To shut the lab donw, the processes can be stopped with CTRL + C and the containers removed through:

```powershell
docker compose down
```



&#x09;



&#x20;

