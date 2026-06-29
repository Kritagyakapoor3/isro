# Packet Loss

## Description

Packet loss occurs when data packets fail to reach their destination, resulting in degraded application performance and unreliable network communication.

## Symptoms

* Packet loss greater than 5%
* Slow application response
* Video and voice quality degradation
* Frequent retransmissions

## Root Cause

* Network congestion
* Faulty interfaces
* Physical link degradation
* Buffer overflow

## Detection Rule

Packet Loss > 5%

## Affected Components

* MPLS Links
* SD-WAN Tunnels
* Branch Routers

## Recommended Action

1. Identify the affected interface.
2. Check for congestion.
3. Shift traffic to backup path.
4. Replace faulty hardware if required.

## Severity

HIGH

## Estimated Time to Impact

5–10 Minutes
