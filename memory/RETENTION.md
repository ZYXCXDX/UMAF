# Memory Retention and Deletion

## Retention schedule

Every memory class must have an owner, purpose, default retention, review trigger, and deletion method. Retain data only as long as necessary for the declared purpose or a documented legal/operational requirement.

| Class | Default retention approach | Review trigger |
|---|---|---|
| working context | Delete after task completion unless an active workflow requires it | Task closure |
| session state | Retain until workflow/session expiry | Session completion or timeout |
| project memory | Review at project milestones and periodically | Material project change or expiry date |
| procedural memory | Retain while current and verified | Tool/runtime/procedure change |
| reference knowledge | Retain while source is valid and useful | Source update or freshness window |
| audit metadata | Follow the organization's audit schedule | Policy/legal review |

These are policy defaults; the data owner must define exact durations for the deployment.

## Expiry

Use explicit expiry timestamps or review dates. Expired records are excluded from normal retrieval until reviewed. Do not extend retention automatically because a memory was accessed.

## Deletion process

1. Authenticate the requester and confirm authority.
2. Identify record IDs, namespaces, derived indexes, and replicas in scope.
3. Delete or tombstone the data from active stores.
4. Invalidate caches and retrieval indexes.
5. Apply backup deletion/expiry rules.
6. Record completion status and any technical/legal limitation without retaining the deleted content itself.

## Backup and legal hold

Document backup retention and legal-hold procedures. Where immediate physical deletion is infeasible, prevent the data from returning to active use and remove it on the next controlled backup lifecycle event unless a valid hold applies.

## Audit

Record memory ID, action, requester/approver, timestamp, scope, stores affected, and result. Never copy sensitive memory payload into the audit log.
