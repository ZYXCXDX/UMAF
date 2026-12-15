# Observability

## Objectives

Observability must make execution behavior diagnosable, measurable, and auditable without collecting unnecessary sensitive content.

## Signals

- **Events:** task/agent/workflow state transitions and policy decisions.
- **Logs:** structured diagnostics and sanitized failures.
- **Metrics:** rates, counts, durations, queue depth, resource usage, and cost.
- **Traces:** causal spans across orchestrator, agents, providers, tools, and storage.
- **Audit records:** attributable security-relevant decisions and side effects.

## Correlation model

Use trace ID, workflow ID, task ID, agent-run ID, tool-invocation ID, and parent/child span IDs. Propagate correlation across handoffs and provider calls. Record schema/policy versions needed to reproduce a decision.

## Minimum event fields

Timestamp, event type, actor ID, resource/tool ID, task/workflow ID, status, duration, sanitized error category, environment, and policy version where relevant.

## Privacy and security

Do not log secrets, raw credentials, hidden reasoning, or unrestricted prompt/output payloads. Apply redaction before export, access controls, retention, and environment separation. Store detailed payloads only where necessary, authorized, and time-limited.

## Reliability

Define buffering, sampling, delivery guarantees, clock synchronization, and behavior when telemetry storage is unavailable. Failure of telemetry must not silently disable authorization or safety enforcement.

## Operational dashboards

Track acceptance success, failure class, policy denials, retries, handoff failures, queue/latency percentiles, provider/tool availability, fallback, approval wait time, cost/usage, memory retrieval errors, and evaluation regressions.
