---
command: spec-specify
contract_version: "1.0"
last_reviewed: 2026-10-17
---

# Expectations — /spec-specify

Use these expectations when verifying the archived certification workflow. Read [the current delivery policy](../../../system/review-led-delivery.md) for ordinary command behavior.

## 1. Purpose

Create a new feature spec with user stories, Mermaid flowcharts, AC, and FR.

`--no-review` / `-N` removes the spec-review obligation from the goal and its checklist. Preparation may close after structural validation and the remaining receipts; no semantic review receipt or readiness is created, and progression gates continue to require current review evidence. Without either flag, a real current spec review remains required.

## 2. Preconditions

- `.specs/project.md` exists.
- `Feature description supplied as argument.`

## 3. Observable Signals

**stdout must_contain:**
- "spec.md created"
- "<feature>"
- "Penflow contract:"

**stdout must_not_contain:**
- "Traceback"
- "TBD"

**stderr:**
- "_(none expected on happy path)_"

## 4. Filesystem Effects

**create:**
- `.specs/features/<feature>/spec.md`
- `.specs/features/<feature>/changelog.md`

**update:**
- `.specs/roadmap.md`
- `.specs/changelog.md`

**optional:**
- `.specs/features/<feature>/seed.md`
- `.specs/features/<feature>/spec.md` section `## Clarifications` (Step 5.9 Clarify gate, when ambiguities were resolved)
- `.specs/features/<feature>/spec.md` section `## Penflow Contract`
- `penflow/flow-ui-contract/` for UI features
- `penflow/semantic-ui-tree.json` for UI features
- `penflow/code-ir.json` for UI features

**forbidden:**
- `src/`

## 5. Git Effects

**expected dirty paths:**
- `.specs/features/<feature>/`

**forbidden changes:**
- _(none)_

**commit expectations:**
- `spec: add <feature>`

## 6. Produced Artifacts

- path: `.specs/features/<feature>/spec.md`
  must_contain_sections:
  - "User Scenarios"
  - "Acceptance Criteria"
  - "Functional Requirements"
- proof boundary: when `## Clarifications` is written it carries `### Session YYYY-MM-DD` with at most 5 accepted `- Q: ... -> A: ...` bullets per session, no duplicate bullets, and AC-/FR-/SC- numbering is preserved (text edited in place, never renumbered)
- proof boundary: native QE Analysis from `system/qe-analysis.md` enriches risks, expected evidence, non-functional expectations, gaps, and review/audit/test boundaries; user hooks are extension-only
- stdout marker: `Penflow Contract Verdict: ABSENT | READY | FAIL | BLOCKED`
  - `ABSENT`: unrequired non-UI inspection has no workspace.
  - `READY`: required planning artifacts and ID mappings are available; `certified: false`.
  - `FAIL` / `BLOCKED`: invalid or missing required preparation input; no certification is implied.

### C51 stage evidence

- This command prepares inputs; no runtime report/build manifest or final certificate is required before its producing/test stage.

## 7. Exit Codes

| Code | Meaning | Operator action |
|------|---------|-----------------|
| 0    | success | nothing |
| 1    | drift   | inspect report, fix divergence |
| 2    | blocked | restore precondition, retry |

## 8. Outcome Matrix

- **success:** every `must` rule passes, exit_code == 0
- **drift:** at least one `must` rule fails, command exited 0
- **blocked:** precondition missing or artifact missing
- **error:** command itself crashed (exit_code != 0)

## 9. Runtime Profile

- Typical range: 30–300 seconds
- Factors: Scope analysis, story count, mockup generation

## 10. Post-run Checks

- [ ] spec.md has Gherkin + Mermaid per user story
- [ ] FR list maps each AC
- [ ] Native QE Analysis applied: dimensions, gates, expected evidence, gaps, and boundary note are recorded
- [ ] If `## Clarifications` exists: ≤ 5 accepted Q/A per session, no duplicate bullets, AC/FR/SC numbering preserved

## 11. Troubleshooting

- **Symptom:** Spec rejected by reviewer
  **Cause:** Missing story or AC
  **Fix:** Re-run with refined description

## 12. Verify Contract

```yaml
verify:
  must:
    - exit_code: 0
    - contains: "spec.md created"
    - contains: "Penflow contract"
    - exists: ".specs/features/<feature>/spec.md"
  may:
    - contains: "Gherkin"
  must_not:
    - contains: "Traceback"
    - contains: "TBD"
```

## 13. Demo Session

### Live Console Output

```
$ /spec-specify "Add filter chips to search results"
> Detected scope: M · Stories: 3 (P1 × 2, P2 × 1)
> Drafting spec.md (9 AC, 11 FR)
> Wrote .specs/features/<feature>/spec.md
> Updated .specs/roadmap.md (checked the matching item)
exit 0
```

### Files Produced

```
.specs/features/<feature>/
├── spec.md                # user stories + AC + FR + Mermaid flowcharts
└── changelog.md           # first entry "spec: add <feature>"
.specs/roadmap.md          # roadmap item checked
.specs/changelog.md        # summary line appended
```

### Aligned / Drift / Missing

- **Aligned:** spec.md exists with Gherkin + Mermaid for every story, ACs numbered, FRs mapped. Exit 0.
- **Drift:** spec contains `[NEEDS CLARIFICATION]` markers > 3, a story lacks Gherkin, or the Clarify gate (Step 5.9) wrote more than 5 accepted questions per session or duplicate clarification bullets. Exit 1 with the gap report.
- **Missing:** `.specs/project.md` not found. Exit 2 with recovery `Run /spec-init first`.

### Runtime Profile (scenarios)

| Scenario | Duration | Driver |
|----------|----------|--------|
| Small spec (1 story) | 30–60s | LLM latency |
| Medium spec (3 stories) | 60–180s | story expansion |
| Large spec (5+ stories + ER) | 180–300s | diagram generation |

### Edge Cases

- Description references a feature that overlaps an existing one: spec-specify proposes a split and writes a `seed.md` for each sub-feature.
- LLM emits Mermaid syntax errors: spec-specify retries once, then fails with the malformed block highlighted.
- Roadmap already has a matching item: it gets checked and linked to the new feature folder.

### Post-run Actions

- **On success:** run `/spec-plan <feature>` next.
- **On drift:** open spec.md, resolve `[NEEDS CLARIFICATION]`, re-run with `--refine`.
- **On blocked:** run `/spec-init`, then retry.

## Requirement evidence integrity (078)

- **Read** [shared review/progression protocol](../../../system/review-protocol.md). Native/provider reviews use complete prepared context, actual raw JSON and current validated receipts. Missing, malformed, stale or partial evidence cannot certify readiness.
- Direct and nested progression retain every unresolved critical clarification and require current semantic Analyze before application code; structural-only diagnostics do not authorize progression.
- Preserve legacy archive interpretation and specialized bootstrap, conventions, finalization, visual and cumulative Penflow checks. Generated review caches remain disposable.
