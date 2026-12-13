# Skill Governance

## Purpose
Skills package repeatable procedures and supporting knowledge for an agent. They are not executable permissions and do not automatically grant access to tools or resources.

## Skill metadata
A skill SHOULD define a stable name, purpose, version, owner, supported agent/runtime assumptions, allowed use cases, exclusions, dependencies, input/output expectations, risk level, and validation method.

## Packaging
A skill may contain a primary instruction file, references, scripts, fixtures, and examples. Keep optional resources close to the skill and document when they should be loaded. Avoid duplicating global policy inside individual skills.

## Safety
Review scripts before execution. Declare network and filesystem behavior. Never embed credentials. Validate untrusted inputs and tool outputs. Require approvals for consequential side effects.

## Quality lifecycle
Draft, review, validate, publish, monitor, deprecate, and retire. Changes to scripts, dependencies, permissions, or supported runtimes trigger review.
