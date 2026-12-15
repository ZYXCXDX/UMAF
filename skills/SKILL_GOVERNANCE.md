# Skill Governance

## Purpose

Skills package repeatable task procedures and supporting knowledge. They do not define agent identity, replace global policy, or grant tool permissions.

## Ownership and metadata

Every maintained skill must have a stable name, concise activation description, owner, version, intended runtime compatibility, supported task class, exclusions, input/output expectations, dependencies, risk level, and validation procedure. The required Agent Skills fields remain name and description; additional metadata must not break compatible clients.

## Lifecycle

1. **Author:** write one focused skill with concrete procedure and output contract.
2. **Review:** check correctness, scope, data handling, and permission assumptions.
3. **Validate:** check frontmatter, directory/name match, links, scripts, and fixtures.
4. **Approve:** assign an owner and compatibility level.
5. **Operate:** monitor usage and report unsafe or stale behavior.
6. **Update:** version changes and test compatibility.
7. **Retire:** remove from discovery and revoke any associated tool access.

## Safety

Review bundled scripts before execution. Declare network and filesystem behavior. Keep secrets out of skill content. Skills must use already-approved tool permissions; a skill cannot silently request more authority.

## Quality gate

A skill is ready when it has a specific trigger, explicit exclusions, validated inputs, observable outputs, a complete procedure, error/escalation behavior, and a testable acceptance standard.
