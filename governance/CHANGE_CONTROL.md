# Change Control Policy

## Scope

Apply change control to agent instructions, skills, providers/models, tools, MCP servers, permission profiles, memory policies, schemas, workflows, runtime settings, and deployment configuration.

## Change classification

| Class | Examples | Required review |
|---|---|---|
| Editorial | Typo, link, clarification without normative change | Documentation owner |
| Contract | Required fields, states, acceptance semantics | Domain owner and adapter review |
| Configuration | Provider, registry, workflow, runtime limits | Configuration owner and test evidence |
| Security | Permissions, secrets, sandbox, network, data classes | Security owner and explicit approval |
| Operational | SLO, monitoring, retention, incident process | Operations and data owner |
| Breaking | Incompatible schema/state behavior or removed mapping | Major-version and migration review |

## Change record

A material change must record ID, owner, reason, affected components, risk/privacy assessment, compatibility impact, validation evidence, approvals, rollout plan, and rollback procedure.

## Release process

1. Create a scoped change proposal and acceptance criteria.
2. Update canonical contracts, schemas, configs, and dependent docs together.
3. Run repository validation and relevant unit/contract/integration/security tests.
4. Review the diff and permissions.
5. Obtain required approvals.
6. Deploy through a staged rollout with monitoring.
7. Confirm post-deployment behavior and preserve the release record.

## Emergency changes

An emergency path requires documented reason, accountable approver, bounded scope, time limit, and retrospective review. Emergency handling does not justify deleting audit history or storing secrets in code.
