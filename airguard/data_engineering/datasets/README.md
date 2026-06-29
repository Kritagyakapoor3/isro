# Network Telemetry Dataset


This dataset represents simulated SD-WAN over MPLS telemetry.


## Sources Simulated

- SNMP
- NetFlow
- Syslog
- SD-WAN Controller Telemetry


## Features

Network:
- bandwidth
- latency
- jitter
- packet loss


Routing:
- BGP status
- OSPF neighbors


Device:
- CPU usage
- memory usage


Prediction Labels:

- NORMAL
- MPLS_CONGESTION
- BGP_FLAPPING
- TUNNEL_FAILURE
- QOS_FAILURE
- ROUTER_OVERLOAD


Purpose:

Train predictive AI models to identify failures before SLA impact.