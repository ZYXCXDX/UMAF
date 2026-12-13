# Observability

## Goals
Make agent behavior understandable, debuggable, and auditable without collecting unnecessary sensitive data.

## Signals
- **Logs:** discrete events and diagnostic messages.
- **Traces:** causal relationships across requests, agents, and tools.
- **Metrics:** counts, durations, error rates, queue depth, token/usage estimates, and cost.
- **Audit events:** security-relevant actions and policy decisions.

## Correlation
Use stable request, workflow, task, agent-run, and tool-invocation identifiers. Propagate correlation identifiers across handoffs.

## Privacy
Redact secrets and minimize prompt/output capture. Define access controls, retention periods, and deletion procedures. Avoid logging full user content by default.

## Operational dashboards
Track task success, failure categories, latency percentiles, retry rates, escalation rates, provider availability, tool failures, and evaluation regressions.
