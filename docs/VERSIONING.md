# Versioning and Compatibility Policy

## Versioned artifacts

Version the framework release, JSON Schemas, agent profiles, skills, workflows, adapters, and provider capability records independently when they have separate release lifecycles. Every machine-readable artifact must declare its schema or contract version.

## Semantic versioning

- **MAJOR:** removes or changes a required field, changes normative behavior, changes state transitions incompatibly, or changes a security guarantee.
- **MINOR:** adds backward-compatible fields, capabilities, adapter mappings, or optional workflow behavior.
- **PATCH:** fixes spelling, clarifies semantics without changing requirements, or corrects non-breaking configuration.

A field addition is not automatically backward compatible if strict consumers reject unknown properties.

## Deprecation lifecycle

Mark an item deprecated, identify its replacement, specify affected versions, publish a migration path, and retain the old contract during the announced compatibility window where safe. Security-critical weaknesses may require accelerated removal and explicit migration.

## Migration requirements

A breaking change must include a migration note, before/after data shape, validation procedure, rollback consideration, and adapter impact. Update schemas, canonical configuration, docs, validator, and compatibility matrix in the same change.

## Release evidence

A release SHOULD include repository validation, schema checks, link checks, adapter compatibility records, test evidence, security/privacy review, and known limitations. Do not infer compatibility from matching version strings alone.
