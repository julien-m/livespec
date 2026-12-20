# Changelog — Design-source-independent UI fidelity

## 2026-12-20 — Fix: retain screen identities and historical E2E applicability

- Screen discovery removes only file extensions from approved screen identifiers. The historical certification workflow retains its E2E requirement for features that declare a Penflow contract. Read [the implementation mapping](implementation.md).

## 2026-12-20 — Fix: isolate historical test collection

- The historical compatibility job collects the marked unit test modules directly. This keeps its public Penflow checkout sufficient without the unrelated normative corpus used by the main unit test job.

## 2026-12-20 — Feature: approved references and matched product captures

- **Type:** Feature
- **Spec modified:** Yes, FR-001–FR-006 and AC-001–AC-006.
- **Code modified:** Delivery policy, spec template, command skills, integration example and public guides. Read [the implementation mapping](implementation.md).
- **Author:** Codex
