---
title: Design-source-independent UI fidelity
priority: P1
feature: 124-design-source-fidelity
status: Implemented
created: 2026-12-20
updated: 2026-12-20
---

# Feature Spec: Design-source-independent UI fidelity

## Header

- **Feature:** Design-source-independent UI fidelity
- **Branch:** `codex/design-independence`
- **Date:** 2026-12-20
- **Status:** Implemented
- **Input:** Deliver approved UI designs with LiveSpec alone and preserve explicitly selected historical verification.

## User Scenarios & Testing

### P1 — Deliver a screen from a transferable approved reference

A team can implement an approved interface with its own design and application tools. Independently test from a local approved export in an installation with no design provider.

```gherkin
Feature: Deliver a screen from a transferable approved reference
  Scenario: Approved PNG with comparable build capture
    Given the feature links an approved PNG for the affected screen state and profile
    When an implementer starts or resumes work on that state
    Then they verify the reference revision, approval and readability before changing the UI
    And the independent reviewer receives the approved PNG and the matching running product capture side by side

  Scenario: Reference lost on resume
    Given an affected state requires an approved reference that has become unreadable
    When an implementer resumes the feature
    Then work on that state waits for the reference and authorized independent work continues
```

```mermaid
flowchart LR
    A[Identify affected states] --> B{Approved reference readable?}
    B -->|Yes| C[Implement and capture running UI]
    B -->|Required and missing| D[Hold affected UI work]
    C --> E[Compare with the approved revision]
    E --> F{Material deviation?}
    F -->|Yes| G[Correct and recapture or record user exception]
    F -->|No| H[Independent review]
    G --> H
```

### P1 — Use the normal workflow without a design tool

A team can ship a feature with functional acceptance evidence and select optional tooling later. Independently test a new project with and without a Level 0 integration and request a diagnostic on a historical project separately.

```gherkin
Feature: Use the normal workflow without a design tool
  Scenario: No design required
    Given the feature has no approved design and no design requirement
    When the team delivers the feature
    Then functional checks and independent review apply
    And design fidelity is recorded as not applicable

  Scenario: Explicit optional design integration
    Given the project owner enables a Level 0 design integration for specify
    When a write-enabled specify phase starts
    Then the phase resolves its own hook context once from the target root
    And removing the integration restores the default behavior

  Scenario: Explicit historical verification
    Given a historical feature has an accepted cumulative contract
    When the user requests its historical verification
    Then the diagnostic retains its accepted inputs and actual verdict
```

```mermaid
flowchart LR
    A[Select command and scope] --> B{Historical verification requested?}
    B -->|Yes| C[Run selected diagnostic]
    B -->|No| D[Use normal project checks]
    D --> E[Resolve opted-in context at the selected boundary]
    E --> F[Independent review]
```

## Acceptance Criteria

### AC-001

For each affected state with a required or approved design, identify its immutable revision or verified content identity, evidence of approval, screen, variant and profile. Verify readability and scope before coding, including handoff and resume. Hold only affected UI work when approval or identity is missing, ambiguous or stale.

### AC-002

Before visual acceptance, the reviewer can inspect approved and running product captures paired per affected state, with matching viewport, appearance and comparable data. Material deviations are corrected and recaptured or recorded with a user-approved exception bounded to the deviation and revision. Missing runtime evidence leaves visual acceptance pending.

### AC-003

A feature with no design requirement can ship on functional criteria without a design provider or provider files. Historical commands remain explicitly selectable and preserve their accepted inputs, verdicts and failures.

### AC-004

Opt-in project design instructions flow through the existing L0–L3 hook resolver at the selected phase boundary. A direct, nested or resumed write-enabled phase consumes its context once per boundary. Read-only previews skip side effects. Removing the integration restores the default path.

### AC-005

Specifications can link a local or shareable approved reference per state. Existing explicit journeys keep precedence. Proposed behavior from a reference requires behavioral corroboration. Existing historical references remain readable by their explicit readers.

### AC-006

An isolated installation exercises approved references from two distinct sources, including a deliberate material mismatch, correction and recapture, and also delivers without design. The compatibility diagnostic is exercised separately with and without its executable, preserving observed results.

## Functional Requirements

### FR-001

Apply one source-independent pre-code policy to direct, delegated, batched and resumed delivery. Covers AC-001.

### FR-002

Use matched runtime and reference evidence in the existing final review. Keep functional, fidelity and regression observations distinct. Covers AC-002.

### FR-003

Make ordinary delivery independent of external design tooling. Preserve the explicitly selected historical diagnostics and their evidence. Covers AC-003.

### FR-004

Use the existing Level 0 integration and hook mechanism for optional design work at the selected phase. Covers AC-004.

### FR-005

Use existing spec Markdown and project design paths for per-state references and preserve behavioral authority. Covers AC-005.

### FR-006

Demonstrate the ordinary and compatibility paths against an isolated candidate before progressing to a separate comparison product. Covers AC-006.

## Key Entities

- **Approved reference** — design view or portable export with its revision, approval scope and evidence.
- **Capture pair** — approved reference and product capture identified by feature, screen, state, variant and profile.

## Edge Cases

An approved portable export can be used without access to the private editable original. A mutable link alone cannot establish identity. A prior baseline, unapproved design or prototype capture cannot substitute for the applicable approval or a running product capture.

## Success Criteria

- **SC-001** — The isolated delivery demonstration verifies both design paths and the no-design path without an installed design provider.
- **SC-002** — Existing explicitly selected historical diagnostics retain their verdicts and missing-executable behavior.

## Related Specifications

Read [Review Led Delivery](../122-review-led-delivery/spec.md#fr-006) for the existing final review. This feature supersedes its requirement to translate approved designs to a common editor. Read [derivation](../045-native-behavioral-specs/spec.md), [design alignment](../047-design-alignment-gate/spec.md), [contract verification](../051-integrate-penflow-primary-ui-contract/spec.md), [resumed verification](../054-migration-planner-penflow-backfill/spec.md), [compiled journeys](../057-cross-feature-user-journeys-v2/spec.md) and [cumulative verification](../077-penflow-cumulative-verdict-consumer/spec.md) for the capabilities and historical scope this change builds on.
