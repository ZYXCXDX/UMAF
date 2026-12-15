# Access Control Model

## Enforcement principle

Authorization MUST be enforced by the runtime, tool gateway, operating system, or trusted integration. Natural-language instructions are not a security boundary.

## Authorization tuple

Evaluate every operation using:

- **Subject:** authenticated user, agent, service, or operator.
- **Action:** list, read, create, update, delete, execute, publish, approve, administer.
- **Resource:** tool, file/path, repository, memory namespace, database, provider, or environment.
- **Context:** task/workflow ID, data classification, tenant, time, region, approval state, and environment.

A decision should return allow/deny plus a reason code and policy version.

## Permission profiles

| Profile | Allowed by default | Explicitly excluded |
|---|---|---|
| read-only | Read approved task/project resources | Writes, command execution, external side effects |
| workspace-write | Read/write scoped workspace | Publish, deploy, credential access, production mutation |
| review-only | Read diffs, artifacts, test output | Modify implementation or approve own work |
| tool-limited | Call named tools with validated arguments | Unlisted tools/actions |
| operator | Perform approved operations in assigned environment | Unapproved privileged administration |

Profiles are policy examples; implementations must define exact resource scopes and deny-by-default behavior.

## Delegation

Delegated permissions MUST NOT exceed the delegator's authority. Delegation must be task-scoped, time-bounded, auditable, and revocable. Do not forward broad credentials or inherit an entire agent's permission set by default.

## Separation of duties

High-impact workflows SHOULD separate implementation, independent review, and approval. A subject must not approve its own privileged action unless a documented emergency policy allows it.

## Revocation and expiry

Permissions must be revocable without deleting audit records. Prefer short-lived scoped credentials. On agent retirement, task completion, or incident response, revoke unneeded access and invalidate active tokens.
