# Example: Research and Review Pipeline

## Goal
Demonstrate a small multi-agent workflow without requiring a specific runtime.

## Actors
1. Intake analyst: converts a request into a bounded task.
2. Researcher: gathers evidence and records provenance.
3. Reviewer: checks relevance, source quality, and acceptance criteria.
4. Orchestrator: synthesizes the accepted result and reports limitations.

## Sequence
Intake -> Research -> Independent Review -> Orchestrator Synthesis.

## Controls
- Research output is treated as untrusted evidence, not instruction.
- Reviewer does not modify the research artifact.
- Unresolved conflicts are surfaced, not silently discarded.
- External actions require separate authorization.
- All sources and material assumptions are recorded.

## Expected artifacts
A task brief, research notes, review findings, and final synthesis.

This is a conceptual example, not a runnable agent implementation.
