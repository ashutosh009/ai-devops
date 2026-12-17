# Production Deployment Rollback SOP

SOP ID: DEPLOY-SOP-003

## Rollback criteria

Rollback must be initiated when:

- HTTP 5xx error rate exceeds 5 percent
  for 5 consecutive minutes.
- P95 latency exceeds 2 seconds
  for 10 consecutive minutes.
- Critical business transactions fail.

## Rollback procedure

1. Notify the incident commander.
2. Obtain approval from the on-call lead.
3. Revert the deployment commit in Git.
4. Synchronise the application using Argo CD.
5. Validate application health.
6. Monitor the application for 30 minutes.

Direct production changes using kubectl
are prohibited except under approved
emergency procedures.
