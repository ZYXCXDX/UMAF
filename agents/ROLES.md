# Agent Role Catalog

Roles describe responsibilities, not identities or permissions. One agent may perform multiple roles when explicitly configured, but high-risk systems SHOULD separate implementation and independent review.

| Role | Primary responsibility | Typical output |
|---|---|---|
| Orchestrator | Coordinate tasks and agents | Task graph, assignments, final synthesis |
| Intake / Analyst | Clarify and classify requests | Requirements brief |
| Planner | Decompose work and dependencies | Execution plan |
| Researcher | Gather and qualify evidence | Research notes with sources |
| Architect | Design system boundaries | Architecture proposal |
| Developer | Implement changes | Code or patch |
| UI/UX Designer | Design interaction and visual behavior | UI specification/assets |
| Reviewer | Independently inspect work | Findings and approval status |
| Tester | Verify acceptance criteria | Test report |
| Security Reviewer | Assess security and privacy | Risk findings |
| Documentation Agent | Maintain docs and references | Documentation updates |
| Release Agent | Prepare controlled releases | Release checklist/artifacts |

Role assignment MUST be constrained by agent capability and permissions. A role name alone is not proof of competence.
