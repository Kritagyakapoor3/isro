# QoS Failure

## Description

Quality of Service (QoS) failure prevents critical traffic from receiving the required priority, causing poor application performance.

## Symptoms

* High QoS drops
* Voice packet delay
* Video buffering
* Business application slowdown

## Root Cause

* Incorrect QoS policy
* Traffic overload
* Queue overflow
* Policy misconfiguration

## Detection Rule

QoS Drop Count > 50

## Affected Components

* Edge Routers
* WAN Links
* QoS Policies

## Recommended Action

1. Verify QoS configuration.
2. Reapply QoS policies.
3. Prioritize critical applications.
4. Monitor queue utilization.

## Severity

MEDIUM

## Estimated Time to Impact

10 Minutes
