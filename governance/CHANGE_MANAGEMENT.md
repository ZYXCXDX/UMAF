# Change Management Runbook

This runbook turns the change-control policy into an operator procedure.

## Intake

Every request must identify the owner, business/technical reason, affected agents/workflows/tools/providers, target environment, intended outcome, urgency, and rollback expectation. Reject requests that do not identify an accountable owner.

## Impact analysis

Review:
- Data classification, provider processing, region, and privacy impact.
- Required permission changes and new external side effects.
- Agent identity, role, capability, and routing eligibility.
- Schema and configuration compatibility.
- Workflow state migration and in-flight task behavior.
- Observability, alerting, retention, and incident response.
- Runtime/provider version changes and fallback behavior.

## Approval gates

Security owner approves permission, secret, sandbox, network, and MCP trust changes. Data owner approves new processing or retention. Workflow owner approves state/acceptance changes. Human release authority approves production publication or deployment.

## Execution

Use a versioned artifact, a staged rollout, pre-deployment checks, and a named operator. Preserve the prior known-good configuration and define stop conditions before rollout.

## Rollback

Stop new assignments, safely checkpoint/cancel in-flight tasks, revert configuration to the known-good version, reconcile side effects, and confirm monitoring returns to baseline. Do not roll back schemas while persisted data remains incompatible without a migration plan.

## Closure

Record deployment version, approval references, test evidence, observed result, incidents, rollback decision, and follow-up work.
