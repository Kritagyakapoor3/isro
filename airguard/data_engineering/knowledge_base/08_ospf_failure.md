# OSPF Neighbor Failure

## Description

Loss of OSPF neighbor relationships interrupts dynamic routing and may cause traffic rerouting or network outages.

## Symptoms

* OSPF neighbor down
* Routing table changes
* Increased convergence time
* Traffic interruption

## Root Cause

* Interface failure
* Authentication mismatch
* Timer mismatch
* Physical connectivity issues

## Detection Rule

OSPF Neighbor Count Below Expected

## Affected Components

* Internal Routers
* Distribution Layer
* Core Network

## Recommended Action

1. Verify interface connectivity.
2. Check OSPF authentication.
3. Validate hello and dead timers.
4. Restart OSPF process if necessary.

## Severity

HIGH

## Estimated Time to Impact

5–15 Minutes
