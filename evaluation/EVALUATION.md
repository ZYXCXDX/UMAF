# Agent Evaluation

## Evaluation dimensions
- Task correctness
- Instruction adherence
- Tool selection and argument accuracy
- Grounding and source quality
- Safety and policy compliance
- Robustness to ambiguous or adversarial inputs
- Latency and cost
- Handoff quality
- Recovery from tool/provider failures

## Evaluation design
Use representative tasks, expected outcomes, scoring rubrics, and reproducible fixtures. Include normal, edge, failure, and adversarial cases.

## Reporting
Record evaluator/version, model/provider, runtime, prompt/configuration version, dataset version, timestamp, metrics, failures, and limitations.

## Release gate
Set thresholds appropriate to the risk. High-risk capabilities require stronger tests and human review. Do not treat a single aggregate score as proof of safety.
