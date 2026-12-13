# Conformance and Compatibility

## Purpose
UMAF uses explicit conformance levels to avoid overstating interoperability.

## Conformance levels
1. **L0 — Referenced:** concepts are mentioned, but no complete mapping exists.
2. **L1 — Documented:** human-readable contracts and operating guidance exist.
3. **L2 — Schema-validated:** configuration validates against published schemas.
4. **L3 — Adapter-mapped:** a maintained adapter translates UMAF concepts into a target platform.
5. **L4 — Runtime-tested:** automated tests verify behavior against a named runtime and version.
6. **L5 — Operationally verified:** deployment evidence, monitoring, security review, and operational acceptance exist.

A system MUST identify the level it has achieved. A higher level requires evidence for all lower levels.

## Compatibility statement template
- Target platform and version:
- UMAF profile/version:
- Supported capabilities:
- Unsupported capabilities:
- Configuration mapping:
- Security boundary:
- Validation method:
- Last verified date:
- Known limitations:

## Versioning
Changes to normative contracts or schemas require a compatibility assessment. Breaking changes SHOULD increment the relevant major version and include migration notes. Runtime-specific behavior belongs in adapter documentation.
