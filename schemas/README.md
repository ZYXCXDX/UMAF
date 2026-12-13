# Schemas

This directory contains machine-readable contracts for configuration and interchange.

## Requirements
- Use explicit schema versions.
- Document required and optional fields.
- Define enums, formats, and constraints.
- Reject unknown security-sensitive fields unless forward compatibility is deliberately designed.
- Include valid and invalid fixtures.
- Keep examples synchronized with schema definitions.

## Current status
Schemas are introduced incrementally. A file is not considered validated merely because it is syntactically valid JSON or YAML; it must also pass the relevant schema and semantic checks.
