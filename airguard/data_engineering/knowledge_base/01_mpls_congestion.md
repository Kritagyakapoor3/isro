# MPLS Congestion

## Description

MPLS congestion occurs when the traffic load exceeds the available bandwidth, resulting in increased latency, jitter, and packet loss.

## Symptoms

* Bandwidth usage greater than 80%
* High latency
* Packet loss increases
* Jitter becomes unstable

## Root Cause

* Heavy application traffic
* Insufficient MPLS bandwidth
* Traffic burst

## Detection Rule

Bandwidth Usage > 80%

## Affected Components

* MPLS Links
* Branch Routers
* SD-WAN Overlay

## Recommended Action

1. Shift traffic to backup SD-WAN tunnel.
2. Prioritize critical traffic.
3. Reduce unnecessary bandwidth usage.
4. Monitor utilization continuously.

## Severity

HIGH

## Estimated Time to Impact

10–15 Minutes
