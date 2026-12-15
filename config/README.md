# Canonical Runtime Configuration

The files in this directory are the canonical UMAF configuration for a default, read-only-first multi-agent team. Unlike tutorial snippets, these are complete, internally linked configuration documents with schemas and cross-file checks.

## Files

| File | Purpose | Schema |
|---|---|---|
| `agent-registry.yaml` | Agent identities, roles, capabilities, permission profiles | `schemas/registry.schema.json` and `schemas/agent.schema.json` |
| `providers.yaml` | Provider protocol, env-variable references, capabilities, data handling, failover policy | `schemas/providers.schema.json` |
| `runtime.yaml` | Limits, retries, security defaults, approval gates, telemetry, memory controls | `schemas/runtime.schema.json` |
| `workflow.yaml` | Research → review workflow with explicit owners, dependencies, timeouts, and failure behavior | `schemas/workflow.schema.json` |

## Activation requirements

The agent profiles start in `configured` state; an actual runtime must validate them and transition them to `available`. Provider entries are disabled by default until an operator supplies an approved base URL, model ID, credential, region, and provider data-handling assessment through the named environment variables.

The default workflow is a read-only research/review scenario. It does not publish, send messages, deploy, purchase, or mutate external systems.

## Environment variables

The primary provider references:
- `UMAF_PRIMARY_BASE_URL`
- `UMAF_PRIMARY_API_KEY`
- `UMAF_PRIMARY_MODEL`
- `UMAF_PRIMARY_REGION`

A fallback provider can be configured through:
- `UMAF_FALLBACK_BASE_URL`
- `UMAF_FALLBACK_API_KEY`
- `UMAF_FALLBACK_MODEL`
- `UMAF_FALLBACK_REGION`

Secret values must be supplied by the runtime environment or an approved secret manager. Never add them to YAML, .env files tracked by Git, prompts, memory, or logs.

## Validation

From the repository root:

```bash
python scripts/validate_repo.py
```

A successful validation confirms repository syntax and cross-file consistency; it does not establish provider account access or runtime execution.
