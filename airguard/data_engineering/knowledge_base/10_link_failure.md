# Physical Link Failure

## Description

A physical communication link becomes unavailable, disrupting connectivity between network nodes.

## Symptoms

* Interface status down
* Complete packet loss
* Traffic rerouted
* Device unreachable

## Root Cause

* Fiber cut
* Cable damage
* Interface hardware failure
* Power outage

## Detection Rule

Interface Status = DOWN

## Affected Components

* MPLS Links
* WAN Interfaces
* Core Switches
* Edge Routers

## Recommended Action

1. Verify physical connectivity.
2. Switch traffic to backup link.
3. Notify service provider.
4. Replace or repair failed hardware.

## Severity

CRITICAL

## Estimated Time to Impact

Immediate
