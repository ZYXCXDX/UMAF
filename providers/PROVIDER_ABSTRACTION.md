# Provider Abstraction Contract

## Purpose

The provider boundary isolates model-vendor request/response details from UMAF agent, task, and workflow contracts. It normalizes transport behavior; it does not make model reasoning or safety behavior equivalent.

## Adapter responsibilities

A provider adapter is responsible for:
- Authentication through runtime-injected credentials.
- Endpoint/model selection and capability metadata.
- Request/response and content-part translation.
- Tool/function-call translation and result normalization.
- Streaming, cancellation, timeout, and connection behavior.
- Token/usage accounting and rate-limit metadata.
- Error/refusal/safety metadata where exposed.
- Structured-output enforcement and validation.
- Retryability and idempotency classification.

## Capability record

For each deployment record provider ID, deployment/model ID, endpoint/region, input/output modalities, context/output limits with units, tool-calling support, structured output, streaming, cancellation, rate limits, data retention/region terms, source URL, verification date, and task-class evaluation results.

## Request invariants

The adapter must preserve task ID, trace ID, data classification, output schema, timeout, and policy metadata. It must not silently broaden data processing or tool access.

## Error normalization

Normalize authentication, rate limit, timeout, unavailable, invalid request, content policy, malformed response, and quota errors. Retry only transient classes within the task budget.

## Security

Resolve credentials from a secret manager or environment. Never log keys or include them in prompts, tool outputs, or memory. Apply provider approval and region checks before sending data.

## Non-equivalence

A common request API does not imply equivalent quality, context behavior, refusal, tool calling, or structured output. Record the exact model deployment used for reproducibility and evaluation.
