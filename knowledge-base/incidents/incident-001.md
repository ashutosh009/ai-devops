# Incident INC-2026-001

Service: Payment API
Severity: P1

## Symptoms

Payment API pods entered CrashLoopBackOff.
Application logs reported database connection refused.

## Root cause

A database security group change removed
the inbound rule for the application.

## Resolution

The approved security group rule was restored.
Database connectivity was verified.

## Preventive actions

Manage security group changes through Terraform.
Require peer review for production network changes.
Implement database connectivity monitoring.

## Incident metrics

Time to detect: 3 minutes
Time to resolve: 18 minutes
