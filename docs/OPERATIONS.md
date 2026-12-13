# Operations Guide

## Before deployment
- Identify accountable owner and operator.
- Document runtime, providers, tools, memory stores, and external dependencies.
- Approve data classifications and provider processing boundaries.
- Establish permissions, quotas, approval gates, and emergency stop controls.
- Define evaluation thresholds and operational SLOs.

## During operation
Monitor availability, latency, failure rates, policy denials, tool side effects, provider fallback, cost/usage, memory behavior, and quality regressions.

## Change management
Changes to models, providers, prompts, skills, tools, permissions, schemas, and workflows SHOULD be versioned and evaluated before rollout. Use staged rollout for material changes.

## Incident response
Contain unsafe capabilities, revoke credentials when required, preserve sanitized evidence, identify affected tasks/data, notify responsible owners, and document recovery.

## Shutdown and retirement
Stop new assignments, allow or cancel in-flight work safely, revoke access, archive required audit evidence, and apply memory/data retention rules.
