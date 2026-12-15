# Model Capability Records

Model capabilities change over time and differ by deployment, region, endpoint, and API version. Never infer capabilities, quality, or availability from a model name.

## Required record fields

- Provider and exact model/deployment identifier.
- Endpoint/API version and region.
- Retrieval/verification date and authoritative source URL.
- Availability/status and applicable account tier.
- Input and output modalities.
- Context window and maximum output limits with units.
- Tool/function calling and parallel-call semantics.
- Structured output mode and validation guarantees.
- Streaming and cancellation behavior.
- Rate limits, quotas, and relevant error signals.
- Data processing, retention, training, and residency terms.
- Pricing/usage metadata source and verification date.
- Runtime versions and task-class evaluations.

## Verification procedure

1. Consult the provider's official model/API documentation.
2. Confirm deployment and regional availability for the actual account.
3. Record limits and terms with units and retrieval date.
4. Run capability tests against the intended runtime.
5. Store benchmark results separately from provider-published specifications.
6. Re-verify after provider/model/API changes.

## Reporting

Distinguish published specifications from independently measured results. Unknown values remain unknown; do not fill them using model naming conventions or third-party assumptions.
