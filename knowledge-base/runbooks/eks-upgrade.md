# EKS Cluster Upgrade Runbook

Runbook ID: EKS-RB-002

## Upgrade procedure

1. Review deprecated Kubernetes APIs.
2. Validate add-on compatibility.
3. Upgrade the staging cluster first.
4. Complete staging validation for 48 hours.
5. Obtain approval from Platform Engineering.
6. Upgrade the production control plane.
7. Upgrade compatible managed add-ons.
8. Upgrade managed node groups.
9. Validate workloads and monitoring.

## Maintenance policy

Production upgrades must be performed on
Saturday between 02:00 and 05:00 IST.

A documented recovery plan is mandatory.
EKS control plane downgrades are not supported.
