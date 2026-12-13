# Access Control Model

## Principles
UMAF recommends identity-based, least-privilege, deny-by-default access. Authorization MUST be enforced by the runtime or integration layer, not merely described in prompts.

## Permission dimensions
- **Subject:** user, agent, service, or human operator.
- **Action:** read, write, execute, delete, publish, approve, administer.
- **Resource:** repository, file path, tool, database, memory namespace, environment.
- **Context:** task ID, data classification, time window, environment, approval state.

## Profiles
Profiles are examples, not universal built-in roles:
- **read-only:** inspect approved resources.
- **workspace-write:** modify scoped workspace files; no external publication.
- **tool-limited:** call only named tools with validated arguments.
- **review-only:** read artifacts and report findings.
- **operator:** perform approved operational actions under change control.

## Delegation
Delegated permissions MUST NOT exceed the delegator's authority. A receiving agent gets task-scoped access, not a copy of the sender's full permission set.

## Separation of duties
High-impact workflows SHOULD separate implementation, independent review, and approval. Emergency exceptions require an owner, reason, expiry, and audit entry.

## Revocation
Permissions MUST be revocable without deleting audit records. Long-lived credentials SHOULD be replaced with short-lived scoped credentials.
