# Enterprise Readiness Guidance

## Status
UMAF is an enterprise-oriented framework foundation. This repository is not a certification, audit opinion, compliance attestation, or guarantee that a consuming deployment meets any particular regulatory or security standard.

## Readiness domains
1. **Governance:** accountable owners, documented policies, change control, risk acceptance, and periodic review.
2. **Identity and access:** authenticated identities, least privilege, scoped credentials, revocation, and separation of duties.
3. **Data protection:** classification, minimization, regional constraints, retention, deletion, and provider review.
4. **Operational resilience:** bounded retries, recovery, backup, incident response, and emergency stop.
5. **Quality assurance:** evaluation datasets, regression gates, independent review, and measurable acceptance criteria.
6. **Observability:** traces, metrics, audit events, redaction, and alert ownership.
7. **Supply chain:** reviewed skills, tools, MCP servers, scripts, dependencies, and model/provider changes.
8. **Human oversight:** approvals for consequential actions and clear escalation paths.

## Evidence expectations
A readiness review SHOULD link each control to an owner, implementation location, test or evidence artifact, review date, and known gap. A written policy alone is not proof of enforcement.

## Deployment profile
Before production use, record deployment scope, data classes, users, providers, agent runtimes, enabled tools, regions, risk acceptance, operational contacts, and rollback procedure.

## Claims
Do not claim certification or regulatory compliance based solely on using UMAF. Organizations must assess applicable obligations and obtain qualified independent advice where needed.
