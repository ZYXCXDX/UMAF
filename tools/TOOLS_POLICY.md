# Tool Governance Policy

## Risk classes

| Class | Meaning | Minimum control |
|---|---|---|
| T0 | Read-only access to public/non-sensitive data | Auth, scope, output validation, rate limit |
| T1 | Bounded write to a scoped workspace | T0 plus path/resource allowlist, diff/checkpoint |
| T2 | External side effect such as send, publish, purchase, or deploy | T1 plus idempotency, audit, explicit approval policy |
| T3 | Destructive, financial, security-sensitive, privileged, or difficult-to-reverse action | Strong human approval, independent verification, rollback/reconciliation plan |

Risk classification is contextual. A read operation on restricted data can be high risk.

## Default policy

Deny by default. Allow only named tools and operations for the active task. Scope access to the narrowest resource and time window. A role, skill, model, or tool description does not grant permission.

## Execution controls

Validate arguments and outputs, enforce quotas/timeouts, sanitize errors, restrict network/filesystem access, bind credentials at runtime, and emit audit events. Prevent an agent from calling an unlisted tool or changing its own permission profile.

## Approval

T2 requires an explicit approval rule and human authorization where the action is externally visible. T3 requires human approval and independent verification except under a documented emergency policy.

## Tool lifecycle

Review publisher/source, versions, dependencies, capabilities, data handling, and side effects before onboarding. Reassess after upgrades. Suspend immediately on suspected compromise. Retire tools by disabling discovery, revoking credentials, and preserving audit history.
