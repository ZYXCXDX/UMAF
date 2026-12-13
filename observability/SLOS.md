# Service Objectives for Agent Systems

SLOs should be defined per workflow class; a single global target rarely reflects different risk and latency requirements.

## Example indicators
- Task completion rate against acceptance criteria.
- End-to-end latency percentiles.
- Tool/provider availability and timeout rate.
- Handoff acceptance and failure rate.
- Human approval wait time.
- Policy denial and unsafe-action attempt rate.
- Evaluation regression rate.
- Cost or token usage per accepted task.

## Example objective template
- **Service/workflow:**
- **User-visible outcome:**
- **Measurement window:**
- **SLI definition:**
- **Target:**
- **Exclusions:**
- **Alert threshold:**
- **Owner:**
- **Review date:**

## Safety guardrails
Do not optimize latency or completion rate by weakening authorization, skipping validation, or suppressing human approval. Safety and data protection objectives are constraints, not optional performance trade-offs.
