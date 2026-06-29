# High Latency

## Description

High latency increases communication delay between network devices, affecting real-time applications such as VoIP, video conferencing, and cloud services.

## Symptoms

* Latency above 100 ms
* Slow application performance
* Delayed responses
* Poor VoIP quality

## Root Cause

* Congested MPLS network
* Long routing paths
* Link saturation
* Router processing delays

## Detection Rule

Latency > 100 ms

## Affected Components

* MPLS Core
* WAN Links
* SD-WAN Overlay

## Recommended Action

1. Identify congested routes.
2. Optimize routing policies.
3. Redirect traffic through alternate paths.
4. Monitor latency continuously.

## Severity

MEDIUM

## Estimated Time to Impact

10–20 Minutes
