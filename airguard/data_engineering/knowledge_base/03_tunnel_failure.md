# SD-WAN Tunnel Failure

## Description

Loss or degradation of IPSec tunnel connectivity.

## Symptoms

* Tunnel health below 50%
* High packet loss
* Increased jitter

## Root Cause

* MPLS underlay issue
* IPSec negotiation failure
* WAN outage

## Detection Rule

Tunnel Health < 50

## Affected Components

* IPSec Tunnel
* SD-WAN Overlay
* Branch Connectivity

## Recommended Action

1. Switch to alternate tunnel.
2. Verify IPSec status.
3. Check MPLS connectivity.
4. Restart tunnel if required.

## Severity

HIGH

## Estimated Time to Impact

5 Minutes
