# Operations Runbook

## Ownership

Every deployment must name an accountable service owner, technical operator, security contact, data owner, and approval authority. Record escalation contacts in the deployment's private operations record, not in public configuration files.

## Pre-deployment gate

- Confirm runtime and provider versions and approved processing regions.
- Confirm agent registry, workflow definitions, and permissions match the release.
- Verify secret injection and rotation; ensure no credentials are committed.
- Test sandbox, filesystem, network, and tool restrictions.
- Confirm external side effects have idempotency keys or reconciliation.
- Confirm human approval paths and an emergency stop mechanism.
- Run schema validation, integration tests, security tests, and representative workflow evaluations.
- Verify audit events, redaction, retention, backup, and alert routing.

## Daily operation

Monitor task success against acceptance criteria, queue depth, latency percentiles, provider availability, tool errors, policy denials, approval wait time, retries, fallback events, memory retrieval failures, and cost/usage. Investigate changes from the established baseline rather than optimizing a single aggregate metric.

## Incident procedure

1. Stop or isolate the affected agent, tool, provider route, or workflow.
2. Revoke compromised credentials and rotate affected secrets.
3. Preserve sanitized audit and trace evidence.
4. Identify affected tasks, users, data classes, providers, and downstream side effects.
5. Notify responsible owners under the organization's incident policy.
6. Recover from the last known valid state; reconcile non-idempotent actions before retrying.
7. Document root cause, remediation, and regression tests.

## Change and rollback

Version prompts, skills, schemas, registry, workflow, providers, and permissions. Roll out material changes gradually. Keep a known-good configuration and rollback procedure. Do not hot-edit permissions or production workflows from an unreviewed agent conversation.

## Shutdown and retirement

Stop new task assignment, cancel or safely complete in-flight work, reconcile outstanding side effects, revoke credentials, preserve required audit records, and apply memory/data retention rules. Mark retired agents unavailable while retaining their historical identifiers.
