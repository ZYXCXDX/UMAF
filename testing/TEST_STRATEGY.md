# Testing Strategy

## Test layers
1. **Static checks:** Markdown links, formatting, JSON/YAML syntax, schema validation, secret scanning.
2. **Unit tests:** routing rules, policy evaluation, parsers, and adapters.
3. **Contract tests:** provider, tool, MCP, and handoff input/output contracts.
4. **Integration tests:** multi-agent workflows with controlled fixtures.
5. **End-to-end tests:** representative user tasks through the full runtime.
6. **Adversarial tests:** prompt injection, tool misuse, data leakage, and malformed outputs.
7. **Resilience tests:** timeouts, rate limits, provider outages, retries, and partial failures.

## Test data
Use synthetic or approved sanitized data. Never commit private user data or production credentials.

## Acceptance
Each workflow should define observable success criteria, failure conditions, and evidence required for completion.
