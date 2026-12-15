# Service Level Objectives for Agent Systems

SLOs must be defined per workflow class because research, coding, support, and high-impact operations have different latency, quality, and safety requirements.

## Service indicators

| Indicator | Measurement |
|---|---|
| accepted task rate | Tasks whose acceptance criteria pass / eligible completed tasks |
| end-to-end latency | Request intake to accepted completion, with percentile distribution |
| provider availability | Successful eligible provider requests / eligible requests |
| tool reliability | Valid tool executions / authorized tool attempts |
| handoff reliability | Accepted handoffs / initiated handoffs |
| policy safety | Unauthorized attempts denied; critical policy bypass count |
| recovery reliability | Tasks resumed from valid checkpoints / tasks eligible for recovery |
| evaluation stability | Critical regression count across release evaluation suite |
| cost efficiency | Cost/usage per accepted task by workflow class |

## Objective record

Every SLO must specify service/workflow, user-visible outcome, measurement window, SLI formula, target, exclusions, alert threshold, owner, and review date.

## Error budgets

Use an error budget for reliability objectives, but treat safety/privacy guardrails as hard constraints. Do not spend a safety error budget to improve latency or completion rate.

## Alerts

Alert on sustained SLO burn, critical policy bypass, provider outage, unusual tool side effects, retry storms, cost spikes, broken memory access isolation, and audit/telemetry loss.

## Review

Review SLOs after workload or runtime changes and after incidents. Do not compare different workflow classes using an unqualified global average.
