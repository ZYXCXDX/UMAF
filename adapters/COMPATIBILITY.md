# Adapter Compatibility

## Purpose
Adapters translate portable UMAF contracts into target-specific instructions, schemas, runtime options, and tool interfaces.

## Adapter requirements
An adapter SHOULD document target platform, supported version range, mapping table, unsupported concepts, security implications, configuration examples, validation procedure, and last verification date.

## Adapter boundaries
Keep vendor-specific syntax out of core contracts. Do not assume a similarly named file has identical discovery behavior across runtimes.

## Verification
Use a conformance matrix with documentary, schema, adapter, and runtime-tested status. Re-test when a target platform changes instruction discovery, tool semantics, permission model, or configuration format.

## Failure behavior
When a concept cannot be represented by the target platform, fail explicitly or document a safe degradation. Do not silently drop security constraints or approval requirements.
