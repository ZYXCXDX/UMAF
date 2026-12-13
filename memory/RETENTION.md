# Memory Retention and Deletion

## Retention schedule
Every persisted memory class SHOULD define a default retention period, purpose, owner, and review trigger. Retain data no longer than needed for that purpose unless a documented legal or operational requirement applies.

## Expiry
Use explicit expiry timestamps or review dates. Expired memories SHOULD be excluded from normal retrieval until reviewed.

## Deletion
Deletion requests must identify the relevant subject and scope, verify authorization, remove data from active stores and indexes, and record completion status without retaining the deleted content itself.

## Backups and derived stores
Document backup retention and deletion limitations. Where immediate deletion is infeasible, prevent the data from being restored into active use and remove it at the next controlled backup lifecycle event.

## Audit
Record memory ID, action, requester/approver, timestamp, scope, and status. Do not copy the sensitive memory payload into the audit log.
