# Implementation — Design-source-independent UI fidelity

## Requirement Mapping

| Requirement | File(s) | @spec Anchor | Status | Last Verified |
|---|---|---|---|---|
| FR-001 | Read [the common policy](../../../system/review-led-delivery.md#approved-mockup-fidelity) and [parallel ownership](../../../system/parallel-delivery.md). | FR-001 approved source | Policy in place | 2026-12-20 |
| FR-002 | Read [the matched-capture policy](../../../system/review-led-delivery.md#approved-mockup-fidelity), [the comparison protocol](../../../system/testing/design-alignment.md) and [the comparison tests](../../../tests/test_design_alignment_command_contract.py). | FR-002 review evidence | Installed browser exercise | 2026-12-20 |
| FR-003 | Read [the public workflows](../../../README.md#deliver-without-a-design-reference), [the compatibility instructions](../../../README.md#compatibility-and-historical-diagnostics), [the bootstrap regression test](../../../tests/test_spec_init_autonomous_bootstrap.py) and [the historical E2E applicability test](../../../tests/test_evidence_policy.py). | FR-003 independent delivery | Neutral install and opt-in compatibility checks | 2026-12-20 |
| FR-004 | Read [the hook procedure](../../../system/integrations.md#runtime-injection), [specify](../../../.agent-sync/skills/spec-specify/SKILL.md) and [plan](../../../.agent-sync/skills/spec-plan/SKILL.md). | FR-004 opt-in hooks | Policy in place | 2026-12-20 |
| FR-005 | Read [the Screens template](../../../system/templates/spec-template.md#screens), [reference resolution](../../../validator/registry_links.py), [the source signal tests](../../../tests/test_visual_feature_source_signals.py) and [the screen identity test](../../../tests/test_design_direction_carry.py). | FR-005 reference data | Targeted runtime checks | 2026-12-20 |
| FR-006 | Read [the installed candidate test plan](plan.md#testing-strategy) and [CI selection checks](../../../tests/test_generation_ci_selection.py). | FR-006 independent demonstration | Local recipe passed on installed candidate | 2026-12-20 |

## Acceptance Criteria Mapping

| AC | Evidence | Status |
|---|---|---|
| AC-001 | The installed resolver refused mismatched bytes and an unreadable reference. It accepted the updated approved fingerprint. The resumed workflow held the affected work. | Installed local exercise passed |
| AC-002 | Chromium detected the injected drift and produced matching reference and product images after correction for two distinct sources. | Installed local exercise passed |
| AC-003 | A fresh install worked with no Penflow CLI or package. Separate compatibility cases passed with the pinned CLI. | Both paths exercised |
| AC-004 | An opted-in local hook ran once at the direct and nested boundaries. Resume reused the applied context, and preview had no side effects. | Direct, nested, resumed and preview paths exercised |
| AC-005 | The spec-relative table declares state, variant and profile. Unreadable and neighboring references are covered by targeted tests. | Runtime checks passed |
| AC-006 | Isolated install with both approved sources, no-design control, provider traps and explicit compatibility. | Local exercise passed |

## Files Created/Modified

Read [the scope table](plan.md#implementation-plan) for the documentation, skill and runtime boundaries. Track outstanding checks in [progress](progress.md).
