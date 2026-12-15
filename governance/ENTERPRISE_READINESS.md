# Enterprise Readiness Framework

## Status and claim boundaries

UMAF is enterprise-oriented guidance and starter controls. It is not an audit opinion, certification, penetration test, legal interpretation, regulatory compliance attestation, or guarantee that a deployment is secure.

## Readiness domains

| Domain | Required operational evidence |
|---|---|
| Governance | Accountable owners, approved policies, decision records, periodic control review |
| Identity/access | Authenticated identities, scoped permissions, delegation limits, revocation tests |
| Data protection | Classification, provider approval, region, minimization, retention, deletion tests |
| Runtime safety | Sandbox, network/filesystem restrictions, quotas, approval gates, emergency stop |
| Supply chain | Reviewed dependencies, skills, MCP servers, tool publisher/version records |
| Quality assurance | Evaluation dataset, acceptance thresholds, regression and adversarial test results |
| Observability | Trace correlation, metrics, redaction, audit events, alert ownership |
| Resilience | Retry budgets, idempotency, checkpoint/recovery, backups, incident exercises |
| Human oversight | Named approval authority, clear escalation, independent review for critical changes |
| Change control | Versioned config, staged rollout, rollback evidence, migration records |

## Evidence record

For each control capture control ID, owner, deployment scope, implementation location, test procedure, expected result, actual result, evidence artifact, review date, and open gaps. A policy document alone is not evidence that the control is enforced.

## Production gate

A deployment is not production-ready until high/critical risks are accepted by an accountable human, critical security tests pass, data flows are approved, external side effects are governed, and monitoring/incident response are staffed.

## Compliance claims

Map applicable legal/regulatory obligations separately. Do not claim certification or compliance merely because a system uses UMAF or passes this repository's validator.
