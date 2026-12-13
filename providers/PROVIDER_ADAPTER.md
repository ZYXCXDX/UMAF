# Provider Adapter Guide

## Purpose
Define a boundary between provider-specific model APIs and provider-neutral agent contracts.

## Adapter responsibilities
- Model discovery and capability metadata
- Request/response translation
- Tool/function calling translation
- Streaming and cancellation behavior
- Usage, rate-limit, and error normalization
- Safety and policy metadata where exposed
- Retry and timeout behavior
- Provider-specific feature declarations

## Capability metadata
Do not infer capabilities from model names alone. Record source, retrieval date, supported modalities, context limits, tool support, structured output support, and known constraints.

## Secret handling
Resolve credentials from a secret manager or environment at runtime. Never place credential values in adapter configuration committed to source control.

## Fallback
Fallback across providers MUST respect data residency, privacy, policy, and capability requirements. A fallback is not safe merely because another key is available.
