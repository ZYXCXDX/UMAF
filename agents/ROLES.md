# Agent Role Catalog

Roles describe accountability for a class of work. A role does not prove competence and does not grant permissions. The agent profile must declare capabilities; the runtime must enforce authorization independently.

| Role | Owns | Required outputs | Separation guidance |
|---|---|---|---|
| orchestrator | Workflow state, routing, handoffs, completion | Task graph, assignments, final status | Must not self-approve high-impact work |
| intake-analyst | Request normalization and data/risk classification | Requirements brief, constraints, acceptance criteria | Escalates ambiguity rather than inventing requirements |
| planner | Dependency decomposition and sequencing | Executable plan and checkpoints | Does not grant worker permissions |
| researcher | Evidence gathering and provenance | Source-backed research brief | Retrieved content remains untrusted |
| architect | System boundaries and technical decisions | Architecture proposal and ADR | Security review for boundary changes |
| developer | Bounded implementation | Patch/artifact and test evidence | No production publish by default |
| designer | Interaction and visual behavior | UI specification and assets | Accessibility criteria included |
| reviewer | Independent inspection against requirements | Findings and approval recommendation | Read-only where practical |
| tester | Verification against acceptance criteria | Test report and failure evidence | Must not modify implementation to hide failures |
| security-reviewer | Threat/risk assessment | Security findings and remediation gates | Independent for high-risk changes |
| documentation-agent | Accuracy and usability of docs | Updated docs and verified links | Must preserve source-of-truth hierarchy |
| release-manager | Release readiness and rollback | Release checklist and release record | External release requires human authorization |

## Role assignment

An agent may hold multiple roles only when the responsibilities do not conflict. Implementation and independent approval SHOULD be separated for high-impact work. A role is assigned only when the profile declares the required capability and the runtime has granted the necessary permission profile.

## Standard role bundle

A conventional development workflow uses intake-analyst → planner → architect (when needed) → developer → tester → reviewer → release-manager. The orchestrator coordinates state and a human owner approves publication or deployment. Security-reviewer joins when changes affect permissions, secrets, external access, data handling, or execution boundaries.
