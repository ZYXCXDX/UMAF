# Risk Management

## Risk dimensions

Assess confidentiality, integrity, availability, safety, privacy, legal/contractual exposure, financial loss, reputation, and operational continuity.

## Risk workflow

1. Identify assets, actors, trust boundaries, and outcomes.
2. Identify misuse cases, failure modes, and dependencies.
3. Estimate likelihood and impact using the organization's documented scale.
4. Identify preventive, detective, and recovery controls.
5. Determine residual risk and assign an accountable owner.
6. Treat, transfer, avoid, or explicitly accept the risk.
7. Verify controls and reassess after material change or incident.

## Agent-specific threats

Consider prompt injection, tool misuse, confused-deputy behavior, over-delegation, data exfiltration, memory poisoning, stale memory, unsafe code execution, provider substitution, over-autonomy, loop amplification, false completion claims, and retry storms.

## Risk register fields

Use ID, scenario, affected assets, threat actor, preconditions, likelihood, impact, inherent rating, controls, residual rating, treatment, owner, due date, status, and review date.

## Risk acceptance

Residual high/critical risks require explicit approval from an accountable human with authority over the affected asset. Model-generated risk ratings are advisory and MUST be reviewed by a qualified person.

## Continuous review

Reassess after provider/model/tool updates, permission changes, new data classes, workflow changes, security incidents, and changes in the threat environment.
