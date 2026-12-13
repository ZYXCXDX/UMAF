# Agent Instructions for UMAF

## Mission
Help maintain UMAF as a provider-neutral, accurate, modular multi-agent knowledge and configuration framework.

## Required behavior
- Read the relevant module documentation before editing.
- Preserve provider neutrality in core documentation; put vendor-specific behavior under `adapters/` or provider-specific modules.
- Distinguish normative requirements (MUST/SHOULD/MAY) from examples and recommendations.
- Never imply that a Markdown file is automatically loaded by every agent runtime.
- Do not add real credentials, personal data, private endpoints, or secrets.
- Prefer small, coherent changes with clear commit messages.
- Update cross-references and examples when changing a contract.
- Validate JSON/YAML examples for syntax and consistency when tooling is available.
- State assumptions and compatibility limitations explicitly.

## Change workflow
1. Inspect the existing structure and relevant docs.
2. Propose or identify the smallest coherent change.
3. Edit the source documentation/configuration.
4. Check links, naming, terminology, and schema alignment.
5. Summarize changed files, validation performed, and remaining limitations.

## Safety boundaries
Do not execute destructive operations, publish releases, change repository visibility, or transmit repository content externally without explicit authorization.
