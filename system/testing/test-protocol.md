# Test Protocol

> Centralized testing rules for LiveSpec — stack-agnostic, zero hardcoded commands.
> Referenced by `/spec-implement`, `/spec-plan`, and `/spec-check`.

---

Report functional, design fidelity and regression observations separately. Apply [the approved reference procedure](../review-led-delivery.md#approved-mockup-fidelity) for covered UI.

## Optional Playwright regression setup

For a project that uses the Playwright helpers, use this setup when capturing regression baselines.

1. **Playwright installation** — Verify `@playwright/test` is in `package.json` dev dependencies
2. **Visual helper scaffold** — `tests/e2e/helpers/visual.ts` provides `captureBaseline()`, `compareRegression()`, and `compareDesign()` utilities
3. **Design references** — Resolve the approved revision from the feature spec for fidelity comparison, if applicable
4. **Visual test mapping** — `.specs/testing/strategy.md` documents the mapping of features to visual test files (convention: `src/components/Button.tsx` → `tests/e2e/components/**/*button*`)
5. **Baseline storage** — `.specs/features/{NNN}/baselines/` holds baseline PNG files, committed only after Phase 4 non-visual tests pass
6. **Dependencies** — Ensure `pixelmatch` and `sharp` are installed (via `bun add -d` if needed)

Read [`visual-baselines.md`](visual-baselines.md) for screenshot capture protocol and lifecycle rules.

---

## Modules

| File | What it covers | When to read |
|---|---|---|
| [`discovery.md`](discovery.md) | Detect ecosystem, test runners, visual tools, verify & record | `/spec-init` Phase B, `/spec-plan` Step 7.5, first `/spec-implement` if not yet resolved, `/spec-test` Phase 0 |
| [`execution-rules.md`](execution-rules.md) | When to run tests + final validation checklist | Every `/spec-implement` phase 3, 4, 6 and `/spec-test` Phase 4 |
| [`failure-handling.md`](failure-handling.md) | Iteration limits, troubleshooting, error reporting format | On test failure during `/spec-implement` or `/spec-test` |
| [`visual-baselines.md`](visual-baselines.md) | Screenshot capture, comparison, thresholds, archival | UI features only (skip with `--no-visual`) |

All commands come from the **Resolved Test Commands** table in `plan.md` or `.specs/testing/strategy.md`. Never hardcode commands.

`/spec-test` selects useful coverage and executes the relevant checks. Report actual results to the independent review. Capture visual baselines when the project uses them and the scope calls for it.

---

*LiveSpec Test Protocol v1.1*
