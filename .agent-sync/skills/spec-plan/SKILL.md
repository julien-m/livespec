---
name: spec-plan
description: "Prepare a short implementation plan for the requested change."
---
<!-- @spec FR-001: Review led delivery — .specs/features/122-review-led-delivery/spec.md#fr-001 -->


# spec-plan

Read [review led delivery](../../../system/review-led-delivery.md) before acting. Resolve this link from this skill's real directory when installed through symlinks. This is the default for direct, nested, autonomous and resumed work; no extra flag selects it.

Treat [the former certification workflow](certification.md) as an explicit historical diagnostic only. Do not load or execute it during normal delivery. Historical CLI checks keep their real verdicts and never become automatic delivery prerequisites.

Before write-enabled planning, from the target root run `livespec hooks resolve --event before --command plan` with `--feature <slug>` when known. Apply its context once at this boundary, then run `livespec hooks resolve --event after --command plan` with the same project context on completion. Read [runtime injection](../../../system/integrations.md#runtime-injection) for nested runs and previews.

## Work

1. Resolve the feature and read its spec, decisions, project constraints and applicable conventions before planning.
2. Describe the modules/contracts that change, the intended behavior and the useful checks. For affected UI states, record the references, any missing approvals and the runtime capture profiles for review. Use the shared policy's [project convention procedure](../../../system/review-led-delivery.md#conventions-in-plan-and-final-reviews) to connect the applicable rules to decisions in the existing plan.
3. Resolve material contradictions and missing functional choices. Reuse an existing plan review; dispatch a separate plan review only when the user asks for it. No JSON ingestion, reviewer identity gate, review receipt or continuity protocol is required.
4. Save the plan and any available review conclusions, including which rules were checked, where and with what result. Return them to the parent without extra phase agents or goals.
