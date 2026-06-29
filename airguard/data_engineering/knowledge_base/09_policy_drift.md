# SD-WAN Policy Drift

## Description

Policy drift occurs when network devices no longer follow the intended centralized SD-WAN configuration.

## Symptoms

* Traffic routed incorrectly
* Unexpected application behavior
* Policy mismatch alerts
* Configuration inconsistencies

## Root Cause

* Manual configuration changes
* Controller synchronization failure
* Software upgrade issues

## Detection Rule

Policy Version Mismatch Detected

## Affected Components

* SD-WAN Controller
* Branch Devices
* Security Policies

## Recommended Action

1. Compare running and intended configuration.
2. Synchronize with controller.
3. Restore approved policy.
4. Validate routing behavior.

## Severity

MEDIUM

## Estimated Time to Impact

15–30 Minutes
