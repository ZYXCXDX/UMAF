# Provider Adapter Implementation Contract

## Adapter interface

A provider adapter should expose the following logical operations, irrespective of programming language:

- `discover_capabilities(deployment)` — returns versioned capability metadata.
- `validate_request(task, request)` — validates modality, size, schema, policy, and model constraints.
- `invoke(request, context)` — submits a bounded inference request.
- `stream(request, context)` — yields normalized events when streaming is supported.
- `cancel(request_id)` — requests cancellation and reports whether cancellation was confirmed.
- `normalize_error(error)` — maps provider errors to UMAF error categories.
- `usage(response)` — returns normalized token/cost/usage metadata where available.

## Request envelope

Carry task ID, workflow ID, trace ID, agent ID, provider/model deployment, input classification, structured output contract, tool allowlist, deadline, and approved-region constraint. Do not place secret values in the envelope.

## Capability negotiation

Check modality, context size, output size, tool support, structured output, streaming, cancellation, and provider-specific constraints before invocation. Unknown capability is treated as unsupported until verified.

## Retry semantics

Retry only documented transient failures within the overall workflow budget. Authentication, policy, invalid request, and output-schema errors are not provider availability failures. A timeout after a request may have been accepted must be treated as an uncertain result until reconciled.

## Adapter conformance tests

Test authentication failure, malformed input, rate limits, timeout, provider outage, structured-output violation, streaming interruption, cancellation, usage reporting, regional restrictions, and secret redaction.

## Security boundary

The adapter is responsible for preventing unapproved data egress. Fallback must satisfy the same data/region/retention constraints and must be visible in traces.
