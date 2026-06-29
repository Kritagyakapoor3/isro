# BGP Route Flapping

## Description

Frequent changes in BGP routes causing unstable connectivity.

## Symptoms

* High BGP flap count
* Increased latency
* Route instability
* Packet loss

## Root Cause

* ISP instability
* Router overload
* Link failure

## Detection Rule

BGP Flap Count > 10

## Affected Components

* Edge Routers
* MPLS Core
* Branch Sites

## Recommended Action

1. Check unstable BGP peer.
2. Shift traffic to alternate path.
3. Restart BGP session.
4. Verify routing tables.

## Severity

HIGH

## Estimated Time to Impact

5–10 Minutes
