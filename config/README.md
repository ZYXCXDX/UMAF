# Configuration Examples

This directory contains illustrative configuration examples. They are not executable defaults and do not contain credentials.

## Files
- agent-registry.example.yaml — sample agent catalog.
- providers.example.yaml — provider and model capability metadata.
- workflow.example.yaml — bounded workflow illustration.

## Rules
- Copy examples into an environment-specific configuration location before use.
- Replace all placeholders and verify values.
- Resolve secrets through a secret manager or environment injection.
- Validate configuration against the relevant schema.
- Review data classification, permissions, region, quotas, and external side effects.

Do not commit environment-specific secrets or production configuration to this repository.
