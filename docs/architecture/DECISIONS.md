# Architecture Decision Records

Architecture decisions are durable records of choices that affect system boundaries, interoperability, security, or long-term maintenance.

## When to write an ADR
Create an ADR when a decision:
- Changes a normative contract or schema.
- Introduces or removes a provider/runtime dependency.
- Changes authorization, memory, or data handling.
- Selects a coordination or persistence pattern.
- Creates a meaningful compatibility or migration impact.

## Process
1. Describe context and constraints.
2. State the decision and alternatives.
3. Explain consequences and trade-offs.
4. Include security/privacy impact.
5. Define validation and revisit triggers.
6. Link the ADR from affected documentation.

Use the template in templates/adr. Accepted ADRs are historical records; supersede them rather than silently rewriting the rationale.
