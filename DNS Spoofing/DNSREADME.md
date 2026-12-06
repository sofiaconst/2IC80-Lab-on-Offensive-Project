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



Stop the attacker from packet forwarding (run from the arp-attacker shell):

docker exec arp-attacker sysctl -w net.ipv4.ip\_forward=0



Clear the cache on the DNS resolver (specifically, the cache of domains ending in .lab.test) (run from the dns-resolver shell):

unbound-control -c /DNS/unbound.conf flush\_zone lab.test.



To see the normal DNS pipeline working, from victim send (should return 10.10.10.4):

getent ahostsv4 dns-retest.lab.test.



DNS notes:

The only domains that work are those ending in .lab.test.



&#x09;



&#x20;

