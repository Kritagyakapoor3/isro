# Network Telemetry Schema


## Objective

This document defines telemetry parameters collected
from simulated SD-WAN over MPLS network devices.

Telemetry represents real-time network health signals
used by the predictive AI engine.


# Data Collection Frequency

Every network device generates telemetry every:

1 minute


# Identity Features


## timestamp

Description:

Time when telemetry was collected.

Example:

2026-01-01 10:00:00


---


## site_id

Description:

Enterprise location identifier.


Examples:

DELHI_HUB

MUMBAI_BRANCH

PUNE_BRANCH

BANGALORE_BRANCH

NOIDA_DATACENTER


---


## device_id

Description:

Network device generating telemetry.


Examples:

CE_DELHI_01

SDWAN_EDGE_MUMBAI


==============================


# Network Performance Features


## bandwidth_usage_percent


Meaning:

Percentage utilization of MPLS link.


Healthy:

20-60%


Warning:

70-85%


Critical:

85-100%



---


## latency_ms


Meaning:

Time taken for packets to travel.


Healthy:

10-40 ms


Critical:

100+ ms



---


## jitter_ms


Meaning:

Network delay variation.


Healthy:

0-10 ms


Critical:

30+ ms



---


## packet_loss_percent


Meaning:

Packets lost during transmission.


Healthy:

0-1%


Critical:

5%+



==============================


# Device Health Metrics


## cpu_usage_percent


Healthy:

20-60%


Critical:

90%+



---


## memory_usage_percent


Healthy:

30-70%


Critical:

90%+



==============================


# Routing Metrics


## bgp_state


Description:

Shows BGP session condition.


Values:


1 = UP

0 = DOWN



---


## bgp_flap_count


Meaning:

Number of unstable BGP changes.


Healthy:

0-2


Critical:

10+



---


## ospf_neighbor_count


Normal:

3


Failure:

0



==============================


# SD-WAN Tunnel Metrics


## tunnel_health_score


Range:

0-100


Healthy:

90-100


Critical:

Below 50



---


## qos_drop_count


Meaning:

Packets dropped because of QoS issues.



==============================


# AI Prediction Fields


## risk_score


Range:

0-100


Low Risk:

0-40


Medium Risk:

40-70


High Risk:

70-100



---


## failure_type


Possible Values:


NORMAL

MPLS_CONGESTION

BGP_FLAPPING

TUNNEL_FAILURE

QOS_FAILURE

ROUTER_OVERLOAD



---


## failure_in_minutes


Meaning:

Estimated time before service impact.


Example:

20


means failure predicted after 20 minutes.