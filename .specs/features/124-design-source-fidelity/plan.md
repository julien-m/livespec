---
type: plan
title: Design-source-independent UI fidelity
feature: 124-design-source-fidelity
spec_ref: spec.md
created: 2026-12-20
---

# Plan — Design-source-independent UI fidelity

## Summary

Use Markdown reference links and the existing final review for ordinary delivery. Keep historical contract diagnostics explicit.

## Technical Context

The policy, skills and templates are Markdown distributed through LiveSpec's existing projection. The validators are Python, with Typer at the CLI boundary. Existing JavaScript fixture and test generators cover frontend surfaces. Existing file links and hook resolution supply the inputs. No new store, external service, or design SDK is needed.

## Constitution Check

Use one policy for direct, delegated and resumed work. Keep behavioral specs authoritative, protect user-approved evidence and archives, and record actual checks in the existing review. Read [the project conventions index](../../../.conventions/index.md) for inherited code and testing guidance.

## Implementation Plan

```mermaid
flowchart TD
    A{Selected workflow} -->|Ordinary feature delivery| B[Resolve affected states and approval scope]
    A -->|Explicit historical diagnostic| C[Run selected checks and record actual verdict]
    B -->|Readable approved revision| D[Implement and capture matched runtime states]
    B -->|No design requirement| E[Implement and run functional checks]
    B -->|Required reference missing| F[Hold affected UI and continue independent work]
    D --> G[One independent final review]
    E --> G
```

| Contract or module | Decision | Verification |
|---|---|---|
| `system/review-led-delivery.md`, skill sources, projections | Keep one approval and review policy. Assign one owner per editable scope, preserve source identities and pass shared references across boundaries. | Inspect source and installed skill links. Exercise direct, nested and resumed work and a missing required reference. |
| `system/integrations.md`, hook CLI, `spec-specify`, `spec-plan`, `spec-feature` | Reuse the current resolver and precedence. Resolve at the effective phase from the target root, once per boundary. Honor preview and authorization. | Compare no configuration, two explicit integrations and removal. Observe actual hook effects as well as read-only resolution. |
| `## Screens`, native behavioral derivation, artifact inventory | Resolve the explicit state/profile reference relative to the spec. Preserve explicit journey priority and compatibility readers. Treat missing or ambiguous references as unresolved. | Inspect state/profile selection, older projects and missing, duplicate and unreadable inputs. |
| Visual comparison and test generation | Use evidence from the running product and the approved reference. Preserve comparator exit codes and regression baseline workflows. | Test comparable and mismatched support and stale captures. Run generated tests against a consumer. |
| Historical diagnostic commands and CI | Keep previous verdicts, accepted inputs, proofs and missing-tool diagnostics. Ordinary command paths run without a provider. | Use separate current and compatibility runs and exercise explicit historical verification with and without its executable. |

## Testing Strategy

The installed candidate exercises two distinct design sources and a no-design feature. Deliberately introduce a visual difference, correct it and capture the running UI again. Run scoped regressions on hooks, comparison, derivation and migration. Record command outcomes, artifact identity and review result separately.

## Risks & Considerations

A reference may become unavailable or point to a newer revision during a handoff. Require a readable approved revision before affected UI coding resumes. Unsupported or unavailable runtime captures keep visual review pending. Retain the old candidate, prior references and accepted evidence for rollback.
