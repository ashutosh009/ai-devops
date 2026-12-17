# CrashLoopBackOff Troubleshooting Runbook

Runbook ID: K8S-RB-001
Owner: Platform Engineering

## Troubleshooting procedure

1. Check pod status using kubectl get pods.
2. Inspect previous container logs.
3. Review pod events.
4. Verify application configuration.
5. Check database connectivity.
6. Review memory limits and OOMKilled events.

## Internal escalation policy

If the issue persists for more than 15 minutes,
escalate to the Platform Engineering on-call team.

For production workloads, create a P1 incident
if more than 30 percent of replicas are unavailable.

Never restart all production replicas simultaneously.
