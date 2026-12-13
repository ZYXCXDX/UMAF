# Versioning Policy

## Scope
UMAF versions may apply to the repository, individual schemas, adapters, workflows, and skill packages. These scopes SHOULD be versioned independently when their release cycles differ.

## Semantic versioning guidance
- **MAJOR:** incompatible contract, schema, or required behavior change.
- **MINOR:** backward-compatible capability or documentation addition.
- **PATCH:** backward-compatible correction or clarification.

## Compatibility
Document supported versions, deprecated fields, migration steps, and adapter impact. Never infer compatibility solely from a matching version number.

## Deprecation
Mark deprecated items, provide a replacement, state the removal window where applicable, and preserve migration guidance. Security-sensitive deprecations may require accelerated removal.

## Release evidence
A release SHOULD include schema validation, link checks, example tests, adapter status, security review, and known limitations.
