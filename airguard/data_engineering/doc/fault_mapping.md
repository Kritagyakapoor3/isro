# SD-WAN MPLS Fault Scenario Mapping


## Objective

This document defines simulated network failure scenarios.

These scenarios create labelled data for training the predictive AI engine.

The goal is not detecting failures after they happen,
but predicting early warning signals before SLA impact.


================================================


# Scenario 1: MPLS Link Congestion


## Description

Heavy traffic on MPLS backbone link causes performance degradation.


## Real World Example

Too many users accessing ERP/video applications through the same hub link.


## Early Warning Pattern


Time T-30 minutes:

bandwidth_usage = 55%

latency = 25ms

packet_loss = 0%


---


Time T-15 minutes:

bandwidth_usage = 75%

latency = 50ms

packet_loss = 1%


---


Time T-5 minutes:

bandwidth_usage = 95%

latency = 120ms

packet_loss = 6%



## ML Detection Signals

Increasing:

- bandwidth_usage_percent
- latency_ms
- jitter_ms
- packet_loss_percent


## Expected Prediction Output


failure_type:

MPLS_CONGESTION


failure_in_minutes:

15-30 minutes


Recommended Action:

Reroute traffic through backup SD-WAN tunnel.



================================================



# Scenario 2: BGP Route Flapping


## Description

BGP routes repeatedly disconnect and reconnect.


## Cause

- ISP instability
- Router issue
- Link failure


## Early Warning Pattern


Normal:

bgp_state = 1

bgp_flap_count = 0



Warning:

bgp_flap_count = 5



Critical:

bgp_flap_count = 15



## ML Detection Signals

- bgp_state changes
- bgp_flap_count increase
- latency variation



## Expected Prediction


failure_type:

BGP_FLAPPING


Recommended Action:

Switch traffic path and inspect unstable peer.



================================================



# Scenario 3: SD-WAN Tunnel Degradation


## Description

Encrypted IPSec tunnel quality becomes poor.



## Early Warning Pattern


Healthy:

tunnel_health_score = 95

jitter = 3ms

packet_loss = 0



Warning:

tunnel_health_score = 70

jitter = 15ms

packet_loss = 2%



Critical:

tunnel_health_score = 40

jitter = 35ms

packet_loss = 8%



## ML Signals


- tunnel_health_score decrease
- jitter increase
- packet loss increase



Prediction:

TUNNEL_FAILURE



Recommended Action:

Move traffic to alternate tunnel.



================================================



# Scenario 4: QoS Policy Failure


## Description

Important application traffic loses priority.



Example:

Voice traffic competing with downloads.



## Early Warning Pattern


Normal:

qos_drop_count = 50


Warning:

qos_drop_count = 700


Critical:

qos_drop_count = 3000



Other Effects:

- latency increases
- jitter increases



Prediction:

QOS_FAILURE



Recommended Action:

Restore QoS policy.



================================================



# Scenario 5: Router Resource Overload


## Description

Router CPU or memory becomes exhausted.



## Early Warning Pattern


Healthy:

CPU = 35%

Memory = 50%



Warning:

CPU = 75%

Memory = 80%



Critical:

CPU = 95%

Memory = 95%




ML Signals:

- cpu_usage_percent
- memory_usage_percent



Prediction:

ROUTER_OVERLOAD



Recommended Action:

Reduce load or migrate traffic.



================================================


# Risk Score Logic


0-40:

Healthy


40-70:

Warning


70-100:

Failure likely



================================================


# Final AI Goal


Predict:

What will fail?


Explain:

Why risk increased?


Recommend:

What should operator do?