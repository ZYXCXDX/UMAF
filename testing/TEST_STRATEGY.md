# Test Strategy

## Test levels

| Level | Purpose | Typical coverage |
|---|---|---|
| Static validation | Detect malformed or inconsistent repository artifacts | Markdown links, JSON/YAML parsing, schema checks, secret patterns |
| Unit | Verify isolated policy and transformation logic | Routing filters, permission decisions, parsers, retry rules |
| Contract | Verify interoperable inputs/outputs | Agent, task, handoff, provider, tool, MCP schemas |
| Integration | Verify component boundaries | Provider + runtime, memory + access policy, tool gateway + agent |
| End-to-end | Verify complete user workflows | Success, review, approval, cancellation, partial failure |
| Security | Verify controls against misuse | Injection, authorization, isolation, secret redaction |
| Resilience | Verify controlled recovery | Timeout, rate limit, outage, duplicate side effect, checkpoint restore |
| Performance | Verify workload constraints | Throughput, latency, memory, cost, queue fairness |

## Test data

Use synthetic or explicitly approved sanitized fixtures. Do not commit customer data, personal information, production secrets, or live credentials. Label model-dependent expected outputs and define acceptable ranges.

## Required workflow coverage

Every production workflow must test success, invalid input, no eligible agent, permission denial, tool/provider timeout, malformed output, dependency failure, cancellation, approval rejection, and partial side effect. High-risk tools require negative tests proving unauthorized calls are denied.

## Acceptance

Every test must define preconditions, action, expected outcome, observed outcome, evidence, and owner. A failed test is not waived by an aggregate model score. Critical security/safety regressions block release.

## Reproducibility

Record runtime/provider/model versions, schema/config versions, prompts/skills, tool versions, dataset, environment, and execution parameters. Do not claim deterministic output for probabilistic systems without repeated evidence.
