# Provider Abstraction

## Purpose
Separate portable agent contracts from vendor-specific model API behavior.

## Adapter responsibilities
A provider adapter MAY normalize:
- Model identifiers and capability metadata.
- Message and content formats.
- Tool/function calling interfaces.
- Streaming events.
- Token or usage accounting.
- Rate-limit and retry signals.
- Safety or refusal metadata.
- Structured output support.

## Capability discovery
Do not assume models share context limits, modalities, tool semantics, structured output guarantees, or policy behavior. Maintain capability metadata with source and verification date.

## Fallback safety
Provider fallback MUST preserve data classification, regional constraints, tool permissions, and output requirements. Fallback must be visible in execution traces and may require approval for sensitive workloads.

## Avoid false equivalence
A normalized API shape does not make model behavior equivalent. Record model/provider identifiers for reproducibility and evaluation.
