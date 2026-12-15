## Change summary

Describe the problem, intended outcome, and chosen approach.

## Scope and ownership

- **Affected modules:** list every affected directory.
- **Contract owner:** identify the domain owner responsible for the change.
- **Related issue or decision:** link the tracking issue or architecture decision record.

## Compatibility and migration

State whether the change is documentation-only, backward compatible, schema-breaking, adapter-specific, or runtime-behavior-changing. Include migration instructions for renamed fields, changed states, or removed files.

## Validation evidence

- [ ] `python scripts/validate_repo.py` passes locally.
- [ ] JSON Schema changes are validated against every canonical configuration that uses them.
- [ ] Relative Markdown links and file references resolve.
- [ ] Agent Skill frontmatter is valid and the folder name matches the skill name.
- [ ] Runtime-specific claims name a tested version and provide evidence.
- [ ] Failure, cancellation, and approval paths are considered where relevant.

## Security, privacy, and operations

Explain permission changes, data classes, external side effects, secret handling, audit impact, failure recovery, and rollback behavior. State why any new permission is necessary and how it is constrained.

## Known limitations

List checks not run, unsupported runtimes, unresolved risks, and follow-up work. Do not mark an item complete without evidence.
