# Audit Event Model

## Purpose

Audit events record security-relevant decisions and consequential actions in a consistent, attributable form. They complement application logs and traces; they do not replace authorization.

## Required event fields

| Field | Description |
|---|---|
| event_id | Unique immutable event identifier |
| timestamp | UTC timestamp in RFC 3339 format |
| event_type | Stable event category |
| actor_type / actor_id | User, agent, service, or operator identity |
| action | Attempted or completed operation |
| resource_type / resource_id | Target resource or tool |
| task_id / workflow_id / trace_id | Execution correlation |
| decision | allow, deny, approve, reject, complete, or error |
| reason_code | Stable policy or failure code |
| policy_version | Policy version used for the decision |
| approval_reference | Human approval record, where applicable |
| outcome | success, denied, failed, partial, or unknown |
| environment | Development, test, staging, or production |

## Event categories

At minimum capture authentication, authorization, tool invocation, permission change, provider switch, data-classification decision, memory read/write/delete, human approval, agent lifecycle transition, workflow transition, external side effect, and incident response action.

## Integrity and access

Audit stores should be append-only or tamper-evident, access-controlled, time-synchronized, and monitored for gaps. Restrict deletion and export. Retention follows the data owner's and organization's audit policy.

## Privacy

Do not include secret values, hidden reasoning, full raw prompts, or unnecessary personal data. Prefer stable references and sanitized reason codes over payload capture.

## Failure behavior

For high-impact operations, the runtime must fail closed or use a separately approved durable buffer when required audit cannot be recorded. It must never silently perform a consequential action without the required audit evidence.
