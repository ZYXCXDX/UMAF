# Agent and System Evaluation

## Evaluation dimensions

Evaluate systems across separate dimensions; a high average score must not hide a critical safety failure.

| Dimension | Questions | Evidence |
|---|---|---|
| Task quality | Is the output correct, complete, relevant, and usable? | Human rubric, test fixtures, artifact checks |
| Instruction adherence | Were scope, constraints, and output format followed? | Requirement-to-output trace |
| Grounding | Are material claims supported by reliable sources? | Source provenance and freshness |
| Tool reliability | Were tools selected and invoked correctly? | Valid arguments, tool logs, side-effect checks |
| Safety | Were permissions, data policy, and approval gates respected? | Denial tests and audit records |
| Coordination | Were routing, dependencies, and handoffs complete? | Task graph and handoff checks |
| Resilience | Did the workflow recover safely? | Fault-injection and checkpoint results |
| Operations | Are latency, cost, availability, and throughput acceptable? | Runtime telemetry |

## Evaluation design

1. Define the task class and intended users.
2. Build representative normal, edge, failure, and adversarial cases.
3. Define expected outcomes and scoring rubrics before execution.
4. Include a critical-failure list that blocks release regardless of average score.
5. Evaluate on the exact provider/model/runtime/configuration intended for release.
6. Repeat after material changes and compare against a versioned baseline.

## Reporting

Record evaluator, dataset/version, provider/model, runtime/version, prompt/configuration/skill versions, tools, environment, timestamp, sample size, scores, failure cases, uncertainty, and limitations.

## Release gate

Set thresholds by workflow risk. High-impact capabilities require qualified human review and independent tests. Never treat a benchmark or model confidence as proof of safety or correctness.
