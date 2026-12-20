<!-- LiveSpec traceability anchors -->
<!-- @spec(FR-009) -->
<!-- @spec(FR-011) -->

<!-- @spec(FR-001) -->
<!-- @spec(FR-004) -->

# 🔥 LiveSpec — Specs that live beyond implementation

> A universal, tool-agnostic specification framework with visual diagrams, living documentation, and spec-to-code traceability for AI-driven development.

---

## The Problem

Specs today are **throwaway documents**:

- Written once, never updated after implementation
- No visual diagrams — just walls of text
- No traceability between spec requirements and actual code
- No history of what changed and why
- Tools and AI assistants forget the context

Six months later, nobody knows **why** something was built the way it was.

---

## What LiveSpec Does Differently

| Problem | LiveSpec Solution |
|---|---|
| No visuals | **Mermaid diagrams mandatory** in every spec and plan |
| No traceability | **Implementation mapping** — every spec requirement links to `@spec` anchors in code |
| Specs rot after launch | **Living docs** — specs updated when behavior changes |
| No history | **Per-feature + journey changelogs** — every behavior and journey change is recorded |
| UI behavior hidden in screenshots | **Behavioral specs and journeys** describe interactions and outcomes, with approved design references for visual review. |
| No visual testing | **Playwright baselines** built into implementation + check |
| Unverified delivery claims | The independent reviewer examines concrete checks and runtime observations. |
| Regression flows tied to one feature | **Cross-feature User Journeys v2** — global journeys cover multiple features, compile once, and run as non-regression tests |
| Stack decisions lost | **Stack presets with decision trees** — know WHY you chose each tool |
| One-time init | **Brainstorm-driven init** — AI interviews you before generating anything |
| Tool-specific | **Tool-agnostic** — works with Claude Code or any AI that reads Markdown |

---

Read [the migration plan](docs/review-led-migration.md) before adopting this policy in an existing project.

## How It Works

```mermaid
flowchart LR
    S[Spec and plan] --> I[Implement and run useful checks]
    I --> R[Independent final review]
    R --> C[Correct material findings]
    C --> D[Deliver and report]
```

`/spec-feature` and `$spec-feature` use this short workflow by default, including autonomous and resumed work. Direct implement, fix, test and ship commands use the same policy. An existing plan review remains useful context; another plan review runs only when requested.

Tests, builds, lint and type checks retain their actual results. A failed script, warning, missing baseline or unavailable certification is reported to the final reviewer rather than automatically blocking the feature. The reviewer distinguishes material product defects from administrative failures, irrelevant checks and inherited debt. Essential unverified behavior stays unverified; no failure is relabeled PASS.

A fresh native reviewer examines the complete change, relevant existing code, file placement, conventions, expected behavior and actual check results. The implementer corrects material findings and reruns affected checks without restarting the entire pipeline. Delivery requires that review; minor observations and unrelated failing checks remain visible follow-ups.

Read [the default delivery policy](system/review-led-delivery.md) for the complete workflow. Former skill bodies are retained as `certification.md` beside each compact skill for explicit historical diagnostics. `livespec goal`, `validate`, `conventions`, Penflow and other diagnostic CLI commands keep their real exit codes and historical semantics; they are no longer automatic prerequisites of skill delivery. Existing histories are preserved, and active missions are not silently migrated.

### Deliver from an approved PNG

1. Follow [Quick Start](#quick-start) to initialize your application repository. Export one screen state as PNG from the tool you already use. Save the approved version in `.specs/design/screens/`, for example `profile-ready.png`. Record which revision and screen state the approval covers.
2. Run `/spec-specify "Show the profile summary"`. In `## Screens`, use a row such as the one below, replacing its illustrative values with your reference and approval. Run `/spec-plan` for the resulting feature. Record the viewport, theme, scale and comparable data for the planned capture.

   ```markdown
   | Screen | State | Profile | Reference | Revision | Approval | Expected behavior |
   |---|---|---|---|---|---|---|
   | profile | ready | web-1280-light | [Profile ready](../../design/screens/profile-ready.png) | R2 | Approved review for profile/ready R2 | AC-001 |
   ```

3. Run `/spec-implement` for that feature. Run the application with its normal tooling and capture the real `profile` screen in the `ready` state at the recorded profile. Save the capture outside the design export folder. Link the paired images in the final review. To exercise the comparison, move one visible element, capture the deviation, fix it, and capture again.
4. Check that the review record links the exact approved revision and the final build capture. Read [the approved reference procedure](system/review-led-delivery.md#approved-mockup-fidelity) for missing evidence and user-approved exceptions.

### Deliver without a design reference

1. Initialize a repository with [Quick Start](#quick-start). Run `/spec-feature "Reject a blank project name and preserve the entered values"` in an application with a project form. For a CLI-only exercise, use `/spec-feature "Reject a blank project name with a nonzero exit code"`.
2. Record expected validation and runtime behavior in the spec. Run the application's functional tests and exercise the feature through its actual entry point. For UI, also inspect the running state and any applicable regression captures.
3. Give the review the functional observations, with design fidelity marked not applicable when no design is required or approved. Verify delivery through the feature's ACs and review result.

Use the `/` form in Claude Code and the `$` form in Codex. Both examples use LiveSpec and the application runner. Teams can configure optional design instructions with [the existing hook mechanism](system/integrations.md#runtime-injection).

For automated web comparisons, [ViewTrace](https://github.com/julien-m/viewtrace) can compare exported designs and observations of the running product, then produce a report for the LiveSpec review. Each project chooses its own design and capture tools.

## Conventions

Start reviews from the target project's `.conventions/`, when present, and follow its relevant references. Report the rules checked against the plan or delivered code, with locations and conclusions. Read [the shared convention review procedure](system/review-led-delivery.md#conventions-in-plan-and-final-reviews). Useful deterministic checks inform the final review. The optional `livespec conventions verify --report` remains an explicit diagnostic.

## The 23 Commands

| Command | What it does |
|---|---|
| `/spec-init` | 3-phase conversational brainstorm → generates project profile, stack, `.specs/` structure + CLAUDE.md. `--from-code`: reverse-engineer existing codebase. |
| `/spec-migrate` | Upgrade project to latest LiveSpec version — applies pending migrations, updates local symlinks |
| `/spec-propose` | Analyze project context and intelligently propose the next feature(s) to build |
| `/spec-specify` | Create a spec with user stories, flows, ACs, FRs and applicable design references |
| `/spec-plan` | Plan the affected contracts, implementation, checks and evidence |
| `/spec-implement` | Implement the scoped feature, run useful checks and map the results to the spec |
| `/spec-test` | Run useful functional, fidelity and regression checks against the requested scope |
| `/spec-journey` | Create, edit, bootstrap, impact-check, inspect, compile, and run global User Journeys v2 across multiple features |
| `/spec-check` | Review spec against actual behavior and evidence. Use `--pre-impl` for read-only pre-implementation analysis |
| `/spec-doctor` | Project health audit — orchestrates coherence validation and reports stale mappings, missing tests, runner drift, unenforced hooks, lifecycle gaps, visual orphans |
| `/spec-fix` | Fix implementation gaps from spec-check — functional and visual corrections with retry loop |
| `/spec-explain` | "How does X work?" — living documentation from spec + diagrams + history |
| `/spec-stack` | Evolve your stack and analyze impact on existing features |
| `/spec-feature` | Specify, plan, implement, check and obtain one independent final review |
| `/spec-preflight` | Inspect the prerequisites relevant to the requested work |
| `/spec-hooks` | Show, create, or edit lifecycle hooks for a command |
| `/spec-play-coverage` | Open spec coverage playground with live grep data |
| `/spec-ship` | Batch autopilot: ship multiple features from roadmap end-to-end |
| `/spec-refine` | Iteratively refine existing artifacts (project, feature spec, or plan) via guided conversation |
| `/spec-status` | Display factual status overview of roadmap and features |
| `/spec-refresh-conventions` | Manually initialize or refresh project conventions from the LiveSpec stack |
| `/spec-refresh-from-brainstorm` | Sync brainstorm lifecycle deltas into LiveSpec through an interactive Impact Report |
| `/spec-verify-output` | Verify a command run artifact against its expectations contract |

---

The public runtime supports LiveSpec format 23. Fresh projects start at this format. Existing projects keep their selected runtime until upgraded. Read [the migration and rollback procedure](docs/review-led-migration.md#public-format-23) before moving a project to format 23.

LiveSpec commands are migration-gated: if [`.specs/livespec-version`](.specs/livespec-version) is older than the selected runtime's [`VERSION`](VERSION), normal commands fail before doing work and instruct the user to run `/spec-migrate` or `livespec migrate`. `/spec-init`, `/spec-migrate`, help output, and internal `livespec goal` control-plane calls remain available for recovery.

---

## User Integrations (`~/.config/livespec/*.md`)

LiveSpec supports **user-level Markdown integrations**: drop a `<name>.md`
file under `~/.config/livespec/` and it is automatically injected into the
LLM context of the LiveSpec commands you target via its YAML frontmatter.
This is a hook-resolution **Level 0**, prepended to the existing Global /
Project / Local levels.

```yaml
---
integration: <name>
commands: [specify, plan]   # any subset of .agent-sync/skills/spec-*
phase: before               # before | after (default: before)
mode: extend                # extend | override (default: extend)
order: 100                  # lower = injected earlier
---

<markdown body — injected as-is, with {{feature_name}} etc. substituted>
```

**Opt-in by design.** Without a file in `~/.config/livespec/`, the
framework is tool-agnostic — no warning, no error, identical behavior.
A starter template is shipped under
[`examples/config/mockups.md.example`](examples/config/mockups.md.example).

See [`system/integrations.md`](system/integrations.md) for the full
specification (eligibility rule, override scope, template variables,
inline, delegated and resumed phase semantics). Diagnostic:
`livespec integrations list` or `/spec-hooks <command>`.

Implementation steps and pre-commit finalization use an independent read-only native quality reviewer with effort `high`. Read the [review protocol and legacy user-hook replacement procedure](system/hooks.md#native-quality-review); the review preserves the index and blocks on unresolved findings or incomplete evidence. Existing Spec/Plan, conventions and acceptance gates remain required.

This pattern is independent of `~/.config/livespec/provider.py` (the
existing Python callable that overrides LLM routing).

---

## Quick Start

### Claude Code (recommended)

```bash
# 1. Clone LiveSpec
git clone https://github.com/julien-m/livespec.git ~/livespec

# 2. Install the bootstrap commands globally (required once)
bash ~/livespec/scripts/install.sh

# 3. Initialize LiveSpec in your project (creates .specs/ + CLAUDE.md)
cd your-project
/spec-init

# 4. Discover what to build first
/spec-propose

# 5. Create your first feature spec
/spec-specify "User can receive real-time notifications"

# 6. Generate technical plan
/spec-plan notifications

# 7. Implement with auto-pipeline
/spec-implement notifications

# 8. Add a cross-feature regression journey when a flow spans features
/spec-journey create

# 9. Verify spec vs code
/spec-check notifications

# 10. Explain the feature (living docs)
/spec-explain "how do notifications work?"

# Alternative: full pipeline in one command
/spec-feature "User can receive real-time notifications"
```

### Other AI tools

For any AI tool that reads Markdown, paste the content of `system/spec-system.md` into your tool's context. The spec system is tool-agnostic — any AI that can read `.specs/` will follow the rules.

---

## Workflow Guide

### Manual flow (step by step)

Run each command individually with full control at every stage:

```bash
/spec-specify "User can filter by date"   # 1. Generate spec.md
/spec-plan date-filter                     # 2. Generate plan.md
/spec-implement date-filter                # 3. Implement from plan
/spec-journey create                       # 4. Add cross-feature regression flow
/spec-check date-filter                    # 5. Verify spec vs code
```

### Pipeline flow (`/spec-feature`)

Run the full pipeline in one command with validation gates between each phase:

```bash
# Standard workflow
/spec-feature "User can filter by date"

# Autonomous workflow within the approved scope
/spec-feature "User can filter by date" --auto

# Resume an interrupted pipeline
/spec-feature --resume date-filter
```

### After implementation

```bash
/spec-test date-filter                     # Audit + generate missing tests
/spec-journey impact                       # Detect impacted old journeys
/spec-check date-filter                    # Verify spec-code alignment
/spec-explain "how does date filtering work?"  # Living documentation
/spec-stack                                # View or evolve the stack
```

---

## Command Reference

### `/spec-init`

Initialize LiveSpec through an interactive brainstorm or an observed from-code profile. Autonomous initialization preserves independent native/frontend families, keeps unobserved product facts Unknown and executes actual bounded tooling checks.

Both modes generate the local `.conventions/` index and manifest and exclude them in the project's `.gitignore`, creating it when needed.

```bash
/spec-init                       # Full interactive setup
/spec-init --auto                # Use defaults, skip questions
/spec-init --stack web-realtime  # Skip interview, use preset
/spec-init --from-code           # Reverse-engineer existing codebase into specs
/spec-init --from-code --auto    # Observed bootstrap with useful checks and final review
/spec-init --from-code --auto --force --dir "/path with spaces" # Backed-up recovery
/spec-init --from-code --deep    # Interactive extended scan; rejected in autonomous mode
```

Key flags: `--auto`, `--stack [preset]`, `--from-code`, `--deep`, `--force`, `--dir [path]`, `--dry-run`

Explicit autonomous force recovery backs up prior specs, conventions and integration documents before overwriting owned bootstrap files, preserving custom history and source bytes. Mutable agents use local copies. `--dry-run` previews without project writes; the backend's `--verify-only` rechecks current profile/content identity without mutation. Autonomous `--deep` and conflicting presets fail before writes. Installer, sync, probes and hook subprocesses share one finite budget; backend exit zero alone does not establish that installation is complete: inspect actual integrations and current verification, then include the real outcomes in the shared final review. No goal archive or semantic receipt is required. Tooling READY does not certify application runtime. Conventions are rendered from the ai-ressources clone located as described in [ai-ressources location (`AIRESOURCES`)](#ai-ressources-location-airesources).

### `/spec-propose`

Analyze project context (vision, users, existing features, roadmap) and propose the next feature(s) to build. Read-only — no files created.

```bash
/spec-propose                     # Propose the next feature
/spec-propose --count 3           # Propose 3 ranked features
/spec-propose --role admin        # Focus on admin features
/spec-propose --mvp               # Only MVP-critical suggestions
```

Key flags: `--count N`, `--role [name]`, `--mvp`, `--auto`

### `/spec-specify`

Create a feature spec with user stories, Mermaid flowcharts, AC, and FR.

```bash
/spec-specify "User can upload profile photos"
/spec-specify "Payment processing" --branch --priority P1
```

Key flags: `--branch`, `--no-branch`, `--priority`

### `/spec-plan`

Generate a technical plan with sequence, state, and ER diagrams from a spec.

```bash
/spec-plan profile-photos
/spec-plan profile-photos --review          # LLM plan review (advisory)
/spec-plan profile-photos -r -R             # Review with all configured reviewers
/spec-plan profile-photos --no-contracts
```

Key flags: `--review` (`-r`), `--all-reviewers` (`-R`), `--no-contracts` (`-C`), `--diagram-only` (`-D`), `--auto` (`-a`)

### `/spec-implement`

Auto-implement from plan: code, test, verify, document. Multi-agent by default.

```bash
/spec-implement profile-photos            # Multi-agent (default)
/spec-implement profile-photos --mono     # Single-agent
/spec-implement profile-photos --resume   # Resume interrupted run
```

Key flags: `--mono`, `--economy`, `--resume`, `--no-visual`, `--no-save`, `--step`

The [approved mockup workflow](system/review-led-delivery.md#approved-mockup-fidelity) applies even when skipping legacy visual automation with `--no-visual`.

### `/spec-test`

Run the selected product checks and report observed results. For visual work, keep functional tests, reference fidelity and regression observations distinct.

```bash
/spec-test profile-photos                 # Test one feature
/spec-test --all                          # Test all implemented features
/spec-test profile-photos --audit-only   # Coverage audit only (no generation/execution)
/spec-test profile-photos --no-generate  # Run existing tests, don't generate missing ones
```

Key flags: `--audit-only`, `--no-generate`, `--no-visual`, `--all`, `--auto`, `--update`

### `/spec-journey`

Create and govern cross-feature User Journeys v2. Journey sources live globally at `.specs/journeys/<journey-id>/journey.yaml` and reference every covered feature/FR/AC with qualified `covers` refs. They can be created for old or already implemented features without `/spec-refine`.

```bash
/spec-journey create                       # Interactive journey from free-form intent
/spec-journey bootstrap --from-existing    # Propose journeys for old projects/features
/spec-journey edit onboarding-first-project # Governed edit with decision + changelog
/spec-journey impact                       # Detect changed files touching old journeys
/spec-journey run                          # Execute compiled artifacts or referenced existing tests
/spec-journey list
/spec-journey inspect onboarding-first-project
/spec-journey visual                       # Agent evaluates LLM visual contracts, writes receipts
```

Low-level CLI:

```bash
livespec journey validate [--journey ID] [--feature SLUG] [--json]
livespec journey compile [--journey ID] [--feature SLUG] [--changed] [--force]
livespec journey run [--journey ID] [--feature SLUG] [--impacted] [--all] [--dry-run] [--json]
livespec journey impact --changed-file PATH [--feature SLUG] [--json]
livespec journey migrate --from-v1 [--apply] [--json]
livespec journey visual-verify [--journey ID] [--json]   # verify agent receipts (no model call)
livespec journey list|inspect
```

Read [existing-test journeys](system/testing/existing-test-journeys.md) to register an original Playwright, Vitest or pytest file with its configuration and native selector. References run directly without compilation or copied fixtures; `list`/`inspect` expose them and `impact` tracks their files/config. Empty selections report `no_selection`, dry runs report `planned`, and identical references share one invocation. Declared evidence levels do not imply native application proof.

Generated-mode rules: create/edit compiles once; `run` executes native artifacts without recompiling and fails on stale source or old compiler manifests. XCUITest compilation runs `xcodegen generate` when `project.yml`/`project.yaml` is present. Edits require classification (`regression`, `intentional_update`, `obsolete`, `selector_fix`, or `coverage_expansion`) plus decision, changelog, validation, and run evidence. Visual checks may be native deterministic checks or LLM screenshot checks: the agent evaluates each compiled contract and writes a strict JSON receipt that `livespec journey visual-verify` checks (schema, contract/capture hashes, privacy, verdict). **Read** [`system/testing/user-journeys.md`](system/testing/user-journeys.md).

### `/spec-check`

Compare spec vs actual code — find gaps, verify AC, detect visual drift.

```bash
/spec-check profile-photos
/spec-check                               # Check all features
```

### `/spec-explain`

Living documentation — understand how a feature works from spec + code + history.

```bash
/spec-explain "how do notifications work?"
/spec-explain profile-photos
```

### `/spec-stack`

View current stack, analyze change impact, create Architecture Decision Records.

```bash
/spec-stack                               # View current stack
/spec-stack "migrate from Supabase to Prisma"
```

### `/spec-feature`

Specify, plan, implement, run useful checks and obtain independent final review.

```bash
/spec-feature "Real-time notifications"              # Interactive
/spec-feature "CSV export" --auto                     # Automatic
/spec-feature --resume csv-export                     # Resume
/spec-feature "Dark mode" --mono                      # Single-agent implementation
/spec-feature "Payment processing" --branch --priority P1  # With branch + priority
```

Key flags: `--auto`, `--resume`, `--branch`, `--priority`, `--mono`, `--economy`, `--step`

### `/spec-doctor`

Project-level health audit. `livespec doctor` orchestrates `livespec validate --coherence` and adds practical downstream checks for stale implementation maps, missing mapped tests, runner inclusion, hook enforcement, lifecycle ambiguity, visual evidence orphans, cleanup safety, and `R3.2` traceability infos for mapped files missing `@spec(...)` anchors.

```bash
livespec doctor
livespec doctor --format json
livespec doctor --strict
livespec doctor --fix-plan
```

Key flags: `--format compact|full|json`, `--strict`, `--fix-plan`, `--apply-cleanup`; cleanup planning is read-only and destructive cleanup is refused.

### `/spec-preflight`

Inspect the tooling, authentication and resources needed for the requested work. For design work, verify the selected reference and configured tools.

```bash
/spec-preflight                     # Full preflight check
/spec-preflight --light             # Light check (only new items since last run)
/spec-preflight --regenerate        # Regenerate manifest from stack
```

Key flags: `--light`, `--regenerate`, `--save`, `--no-save`

Runs automatically as part of `/spec-init` (Phase D), `/spec-implement` (Phase 0.5), and `/spec-feature` (Phase 2.7).

### `/spec-refine`

Iteratively refine existing artifacts through guided conversation. Enforces eligibility rules — blocks refinement on specs/plans that already have downstream code.

```bash
/spec-refine                        # Interactive menu
/spec-refine project                # Refine project profile, constitution, or testing strategy
/spec-refine notifications          # Refine a feature spec
/spec-refine 002 plan              # Refine a feature plan
```

Key flags: `--auto`, `--dry-run`

### `/spec-status`

Factual status overview — roadmap items, feature statuses, next actions. Read-only.

```bash
/spec-status                  # Full status
/spec-status --roadmap        # Roadmap only
/spec-status --features       # Features only
/spec-status --json           # Machine-readable output
```

Key flags: `--roadmap`, `--features`, `--json`

> Full command documentation is in `.agent-sync/skills/spec-*/SKILL.md`.

---

## Compatibility and historical diagnostics

Explicit `livespec goal`, `livespec visual-gate` and `livespec finalize` diagnostics preserve their own evidence contracts and exit codes. Historical goal runs retain an outcome goal and an executable stop condition. The generated Git hook is advisory. Migrate LiveSpec-owned hooks explicitly and preserve custom hooks.

For an existing Penflow project, read [the historical certification reference](system/testing/penflow-contract.md). Under an explicitly selected diagnostic, retain the accepted design or implementation profile and independent `--build-manifest` when required. READY inspection and PASS certification have separate meanings. Use the compatible executable for the selected historical operation and keep its actual result. An authorized Brainstorm workspace import is covered by [the installation compatibility procedure](.agent-sync/skills/spec-init/installation.md#optional-historical-workspace-import).

## Project Structure Created by `/spec-init`

```
.specs/
├── README.md               ← Spec registry and artifact index (auto-maintained)
├── spec-system.md          ← The rules (READ FIRST — every tool reads this)
├── constitution.md         ← Project architecture principles
├── project.md              ← Vision, users, constraints (from brainstorm)
├── roadmap.md              ← Feature backlog (MVP / Post-MVP / Future)
│
├── stacks/
│   ├── _default.md         ← Your chosen stack + reasoning
│   └── decisions/          ← Architecture Decision Records (ADRs)
│       └── ADR-001-*.md
│
├── testing/
│   └── strategy.md         ← What to test, how, with which tools
│
├── journeys/
│   └── onboarding-first-project/
│       ├── journey.yaml     ← Global User Journey v2 source
│       ├── compiled/        ← Native compiled artifact + manifest
│       ├── decisions/       ← Required history for governed edits
│       └── changelog.md     ← Journey change history
│
├── features/
│   └── 001-notifications/
│       ├── spec.md          ← WHAT and WHY (user stories, Mermaid flows, AC, FR)
│       ├── plan.md          ← HOW (sequence/state/ER diagrams, file-by-file plan)
│       ├── implementation.md ← WHERE in code (FR/AC → @spec mapping)
│       ├── changelog.md     ← WHEN (every change recorded)
│       ├── journeys.md      ← Generated backlinks to global journeys
│       ├── contracts/       ← API contracts (OpenAPI/GraphQL)
│       └── baselines/       ← Playwright visual screenshots
│
└── changelog.md            ← Global project changelog
```

---

## Installation

### Global bootstrap (required once)

Install the two bootstrap skills that must exist before a project can sync the rest of LiveSpec locally:

```bash
bash ~/livespec/scripts/install.sh
```

This asks `cc-hub` to install only the two bootstrap skills required before a
project has `.specs/`:
- `spec-init` and `spec-migrate` as portable skills for Claude Code and Codex

### Bugfix lane

<!-- @spec FR-012: Bugfix lane commands — .specs/features/084-bugfix-lane/spec.md#fr-012 -->

`/spec-fix <feature> --bugfix` scopes a correction under the [shared delivery policy](system/review-led-delivery.md). The following CLI commands are explicit historical diagnostics.

```bash
livespec bugfix capture --feature <slug> --expect red --command "<python> -m pytest tests/test_x.py"
livespec bugfix gate --feature <slug> --red <red-receipt> [--requirement AC-003]
livespec bugfix capture --feature <slug> --expect green --command "<same command>"
livespec bugfix gate --feature <slug> --red <red-receipt> --green <green-receipt> [--base <rev>]
livespec bugfix record --feature <slug> --red <red-receipt> --green <green-receipt> --summary "<one line>"
```

Eligibility: owner feature with `implementation.md`, no FR/AC/SC definition or Gherkin change, the same regression test RED then GREEN, at most 8 files and 300 lines (override in `.specs/bugfix.yaml`). Exit codes: 0 READY/ELIGIBLE, 1 FALLBACK, 2 usage, 3 invalid configuration.

### Pinned runtime for consumer projects

<!-- @spec FR-013: Docs and migration — .specs/features/083-pinned-runtime-isolation/spec.md#fr-013 -->

Consumer projects should run an immutable LiveSpec snapshot they pin, not the mutable
development checkout. Full reference: [`docs/cli-reference.md`](docs/cli-reference.md#livespec-runtime).

```bash
cd ~/projects/livespec && uv sync    # once: the checkout's venv holds LiveSpec's dependencies
cd ~/projects/livespec && .venv/bin/python -m validator.cli runtime install --source ~/projects/livespec --ref <commit>
# first snapshot via the checkout's own venv; later `livespec runtime install` runs through the shim
export PATH="$HOME/.livespec/bin:$PATH"   # direct shim access (package launchers also dispatch here)
livespec runtime pin                      # in the project: writes .specs/livespec.lock
livespec runtime upgrade --to current     # later, voluntarily; run /spec-migrate if reported
livespec runtime dev --project . --source .   # the LiveSpec repository itself
livespec runtime status --json            # drift findings (also part of livespec doctor)
livespec runtime defect --command '<cmd>' --error '<error>' --feature <slug> --phase <phase>
```

Package installs (editable or wheel, including installations under a Homebrew Python
prefix) generate `livespec` through `validator.entrypoint:main`. Reinstalling the
package therefore preserves dispatch through `$LIVESPEC_HOME/bin/livespec`, or
`~/.livespec/bin/livespec` by default, independent of PATH order. The dispatcher
executes the shim with its own interpreter and standard streams; it never silently
runs the editable checkout. A missing, non-executable or self-referencing shim exits
3 with bootstrap guidance. Bootstrap and explicit maintenance remain available via
`python -m validator.cli`; do not install the package into the runtime home's own
`bin` directory, which belongs to the generated shim.

Fresh machine (no `livespec` CLI yet): `cd <livespec repo> && uv sync && .venv/bin/python -m
validator.cli runtime install --source <livespec repo> --ref <commit from lock>`,
then `<home>/versions/<id>/scripts/link-local.sh <project> <home>/versions/<id>` and
`livespec runtime pin --runtime <id from lock>`. To delete a read-only snapshot:
`chmod -R u+w ~/.livespec/versions/<id> && rm -rf ~/.livespec/versions/<id>`.
Consumer sessions follow [`system/tool-project-boundary.md`](system/tool-project-boundary.md).

Migrating an existing consumer project such as Handy (verified by
`tests/test_runtime_docs.py`). Prerequisite: the LiveSpec checkout has its own environment, `~/projects/livespec/.venv`
(create it once with `cd ~/projects/livespec && uv sync`). The shim written by step 1 runs
that same interpreter, so it keeps LiveSpec's dependencies without an activated venv.

<!-- runtime-migration:start -->
```bash
# 1. Install a snapshot of a committed LiveSpec tree (never the dirty dev checkout) with the
#    checkout's own venv: a bare python3 lacks LiveSpec's dependencies (typer, pydantic).
git -C ~/projects/livespec fetch origin
cd ~/projects/livespec && .venv/bin/python -m validator.cli runtime install --source ~/projects/livespec --ref origin/main
# 2. Put the shim before any editable livespec (e.g. /opt/homebrew/bin/livespec); persist in ~/.zshrc.
export PATH="$HOME/.livespec/bin:$PATH"
hash -r
command -v livespec
# 3. Pin the consumer project to that runtime (lock, .livespec-path, LiveSpec-owned links).
cd ~/projects/handy
livespec runtime pin
# 4. Verify: mode "pinned" and no ERROR or WARNING runtime finding.
livespec runtime status --json
# 5. Commit the portable lock (.specs/.livespec-path and .agent-sync.local/ stay machine-local).
git add .specs/livespec.lock
git commit -m "chore: pin LiveSpec runtime"
```
<!-- runtime-migration:end -->

### Per-project (automatic after bootstrap)

When you run `/spec-init` in a project, LiveSpec syncs `.agent-sync` assets
through `cc-hub`, which materializes the correct Claude Code and Codex provider
outputs. No manual provider-specific installation is needed.

For existing projects initialized before v16, run `/spec-migrate` to migrate to
the `.agent-sync` sync flow.

For other AI tools, paste `system/spec-system.md` into your tool's context.

### ai-ressources location (`AIRESOURCES`)

<!-- @spec FR-007: README documents AIRESOURCES — .specs/features/085-localiser-ai-ressources-sans-chemin-en-dur/spec.md#fr-007 -->

[ai-ressources](https://github.com/julien-m/ai-ressources) is the conventions corpus read by `/spec-init`, the validator, the AST catalog and the conventions gate. Clone it anywhere and run its [`setup.sh`](https://github.com/julien-m/ai-ressources/blob/main/setup.sh): it exports `AIRESOURCES=<absolute path of the clone>` in your shell profile. `AIRESOURCES` is the only location variable.

Every LiveSpec consumer resolves the ai-ressources root of a project with one rule, in this order:

1. the `AIRESOURCES` environment variable, when it is non-empty (an empty or blank value counts as unset; the value is used as is);
2. otherwise the `ai_resources_path` key of the project's `.conventions/manifest.yaml`;
3. otherwise the `` `$AIRESOURCES` = `<path>` `` declaration of the project's `.conventions/index.md`.

A recorded path (steps 2 and 3) is used only when it designates an existing directory: `.conventions/` files are committed and may name another machine's clone, which is why the environment variable wins. There is no other default location. When nothing resolves, LiveSpec reports an explicit error naming the project and every rejected recorded path, ending with:

```text
Run ./setup.sh from your ai-ressources clone, or export AIRESOURCES=<absolute path of the clone>.
```

`livespec conventions compile` then exits 2 with `rulebook_error`, `/spec-init --from-code` stops with exit 2 before writing anything, `livespec conventions verify` reports the error as a `catalog_load_error` blocker, the corpus and rule decision manifests carry a `resolution_error` field, and coherence rule R7.3 reports one ERROR.

---

## Comparison

| Feature | LiveSpec | Spec Kit (GitHub) | APEX (aiblueprint) |
|---|---|---|---|
| Mermaid diagrams | ✅ Mandatory | ❌ None | ❌ None |
| Spec-to-code traceability | ✅ FR/AC → `@spec` anchors with deep-links | ❌ None | ⚠️ Partial |
| Per-feature changelogs | ✅ Yes | ❌ No | ❌ No |
| Visual testing baselines | ✅ Playwright + design fidelity | ❌ None | ❌ None |
| Post-impl test validation | ✅ `/spec-test` (audit + generate + run) | ❌ None | ❌ None |
| Stack presets + decision trees | ✅ Yes | ❌ No | ⚠️ Minimal |
| Brainstorm-driven init | ✅ 3-phase conversation | ❌ No | ⚠️ Partial |
| Gap detection (spec vs code) | ✅ `/spec-check` | ❌ None | ❌ None |
| Living documentation | ✅ `/spec-explain` | ❌ None | ❌ None |
| Stack evolution + impact | ✅ `/spec-stack` | ❌ None | ❌ None |
| Tool-agnostic | ✅ Yes (Markdown-based) | ⚠️ GitHub only | ⚠️ Claude only |

---

## Portability

LiveSpec separates **format** from **automation**:

| Layer | Portable? | Details |
|---|---|---|
| **Spec format** (`.specs/`, Markdown, Mermaid, Gherkin) | ✅ Universal | Any AI tool that reads Markdown can follow the rules in `spec-system.md` |
| **Commands** (`/spec-*`) | ⚠️ Claude Code + Codex | `spec-init` and `spec-migrate` are bootstrapped globally; project commands sync through `.agent-sync` via `cc-hub` |
| **Routing rule** (auto-route to `/spec-*`) | ⚠️ Claude Code + Codex | Project-scoped via `/spec-init`; triggers on `.specs/` presence in cwd |
| **Agents** (multi-agent orchestration) | ⚠️ Claude Code + Codex | Portable `.agent-sync/agents` sources are built into provider-native outputs by `cc-hub` |
| **Shell scripts** (`link-local.sh`, `migrate.sh`, `init.sh`) | ⚠️ macOS | Uses `sed -i ''` (BSD), `open` (macOS), `mktemp` — not tested on Linux |

**For non-Claude AI tools:** paste the content of `system/spec-system.md` into your tool's context. The spec format and rules are tool-agnostic — the automation layer is Claude Code specific.

---

## Multi-Agent Mode (default)

Every feature automatically uses available native subagents for ready independent tasks through [the shared delivery policy](system/review-led-delivery.md#automatic-useful-parallelism). The coordinator identifies dependencies and ownership, dispatches useful work without another opt-in, and integrates the results. Small indivisible work runs directly with a brief concrete reason; no agent-count target or new certification gate is imposed.

```mermaid
flowchart LR
    COORD[Coordinator] --> BACK[Backend and API worker]
    COORD --> UI[UI or canvas worker]
    COORD --> CHECK[Independent checks worker]
    BACK --> INT[Coordinated integration]
    UI --> INT
    CHECK --> INT
    INT --> REVIEW[One final review per feature]
```

```bash
# Automatic useful parallelism (default)
/spec-implement notifications

# Resume an interrupted run
/spec-implement notifications --resume
```

Worker briefs include the repository, workflow, accepted contracts, applicable conventions, exact file or canvas-frame ownership, dependencies, models/roles, actual tool access and permissions, and expected results/evidence. Workers preserve each other's edits and return actual checks to the coordinator; they do not start per-task review chains. An explicit single-agent or read-only request remains binding.

For batches, independent features and ready parts of dependent features can advance together; numbering alone does not impose serial execution. Separate worktrees isolate checkouts when useful and authorized, while the coordinator manages shared contracts, migrations and integration order. In pen.dev, agents may edit disjoint regions of the same canonical product canvas while coordinating shared components and variables. No Superpowers dependency or blanket experimental-team setting is required by this policy; use the host's exposed native delegation capabilities and report actual limitations.

---

## Validator CLI

LiveSpec includes a Python-based validator (`livespec validate`) for structural, coherence, and semantic validation of `.specs/` files.

After installing the package, bootstrap the shim and pin the project as described in
[pinned runtime setup](#pinned-runtime-for-consumer-projects) before using the short
command below. For explicit checkout maintenance, use `python -m validator.cli`
instead of `livespec`.

```bash
# Install
pip install -e .

# Layer 1 — structural validation
livespec validate

# Layer 2 — cross-file coherence
livespec validate --coherence

# Project health — coherence plus implementation/test/runner/hook/evidence drift
livespec doctor

# Layer 4 — LLM-based plan review
livespec validate --plan-review          # Review with first configured reviewer
livespec validate -r -R                  # Review with all configured reviewers
livespec validate --scorecard            # Quality scorecard
livespec validate --contradiction-only   # Contradiction detection
```

### Historical visual diagnostics

When explicitly requested, `livespec visual-gate` inspects legacy workspace evidence and visual registry layout. Read [the CLI reference](docs/cli-reference.md#livespec-visual-gate) for the actual subcommands and exit codes. For current UI delivery, read [the approved reference procedure](system/review-led-delivery.md#approved-mockup-fidelity).

<!-- @spec FR-004: Proof docs — .specs/features/067-visual-preview-proof-publishing/spec.md#fr-004 -->
When the user requests visual annotation links, keep the original capture and use the project's permitted visual preview workflow. Preserve any access or publication limits for the reference and the product capture.

Canonical layout (no duplicate physical copies):

| Path | Role |
|------|------|
| `.specs/design/screens/<slug>/<screen>.png` | Mockup registry. Runtime captures forbidden here. |
| `.specs/design/baselines/<slug>/<target>/<screen>.png` | Approved baseline registry — single physical copy. |
| `.specs/features/<slug>/baselines/<screen>.png` | Relative symlink (or manifest ref). |
| `.specs/features/<slug>/run/<ts>/<target>/<screen>.png` | Runner output. Targets: `web`, `ios`, `android`, `tauri`. |

See [docs/cli-reference.md](docs/cli-reference.md#livespec-visual-gate) for the full contract.

### Historical registry finalization

For the explicitly selected historical workflow, end-of-command registry updates (feature changelog, global `.specs/changelog.md`, README row + Recent Activity, spec status, and the existing roadmap checkbox for Implemented closure) are written deterministically and idempotently by `livespec finalize` under `.specs/.LOCK`. The six registry-finalizing commands (`/spec-specify`, `/spec-plan`, `/spec-implement`, `/spec-fix`, `/spec-stack`, `/spec-feature`) prove the `finalize.registry` goal task with the verify receipt:

```bash
livespec finalize apply  --feature <slug> --command <spec-*> --entry-file <entry.md> [--status <Status>] [--retry]
livespec finalize verify --feature <slug> --command <spec-*> --json
```

Idempotence marker: `<!-- finalize:<cmd>:<date>:<hash8> -->` (identity is `<cmd>` + `hash8`; consistent re-runs are zero-write, while a replay can repair current status/roadmap drift without duplicating changelog entries). Exit codes: `0` OK · `9` BLOCKED (`policy_blocked` lock timeout / `state_invalid` hash mismatch) · `10` verify FAIL (R1/R4/R6 violations or missing marker). `--retry` adds backoff+jitter (~45s budget) for parallel `/spec-ship`. Distinct from Feature 048 *run finalization* (RunArtifact verification) — `livespec finalize` governs registry artifacts only.

Visual closure revalidates C51 under the project write lock immediately before registry decisions and writes; an idempotent return still validates current proof. Nonfinal updates do not check roadmap items.

See [docs/cli-reference.md](docs/cli-reference.md#livespec-finalize) for the full contract.

Plan review configuration (`.specs/semantic/config.yaml`):

```yaml
review_model: openai/gpt-5.4      # reviewer of goals, progressions and delivery lanes
review_max_chars: 60000           # 1000 to 200000; out of bounds is refused
review_reviewers:
  - google/gemini-3.1-pro
  - openai/gpt-5.4
review_confidence_threshold: 3.0
```

`livespec goal render`, `livespec validate --progression` and `livespec delivery` take the reviewer model and budget from `--model`/`--review-max-chars`, else from this file (`review_model`, else the first `review_reviewers` entry), and stop with `review_model_required` when neither names a model.

When a single reviewer returns a suspiciously empty review on a complex plan, the validator automatically cascades to the next configured reviewer. If both agree there are no issues, the plan is validated with high confidence.

---

## Repository Structure

```
livespec/
├── README.md
├── system/
│   ├── spec-system.md              ← Core rules (install in .specs/)
│   ├── constitution-template.md    ← Constitution template
│   └── templates/
│       ├── spec-template.md
│       ├── plan-template.md
│       ├── implementation-template.md
│       ├── changelog-template.md
│       ├── project-template.md
│       ├── testing-strategy-template.md
│       └── roadmap-template.md
├── stacks/
│   └── presets/
│       ├── web-realtime.md
│       ├── web-static.md
│       └── api-rest.md
├── .agent-sync/                    ← Portable source for skills, agents, and rules
│   ├── skills/spec-*/              ← LiveSpec command skills + expectations.md
│   ├── skills/source-command-cli/  ← Codex `/cli` picker for the LiveSpec CLI
│   ├── agents/livespec-*/          ← Portable agent.yaml + prompt.md
│   └── rules/livespec/             ← Rules built by cc-hub for Claude/Codex
└── scripts/
    ├── install.sh                  ← Bootstrap global spec-init/spec-migrate skills through cc-hub
    ├── sync-agent-assets.sh        ← Sync .agent-sync assets into projects through cc-hub
    ├── link-local.sh               ← Backward-compatible wrapper around sync-agent-assets.sh
    └── init.sh                     ← Bootstrap .specs/ structure (shell)
```

---

## License

MIT — see [LICENSE](LICENSE)

### Bounded, necessary validation

Managed `livespec test` and execution capture share a five-minute command budget, including preparation and cleanup. Supported pytest/Cargo tests default to 2s unit, 10s integration and 30s acceptance; other frameworks explicitly report command-only enforcement. Declare justified exact-scope long cases before execution in `.specs/testing/test-budgets.yaml` (maximum ten minutes). Read [the policy and recovery rules](system/testing/execution-rules.md#validation-budgets) and [necessary test scope](system/minimal-spec-scope.md#necessary-validation): reuse adequate tests and stop when relevant checks pass. Pinned projects receive these guards after their explicit runtime update/migration; this change does not alter existing consumer pins.

### Local Vitest execution observations

Observe an existing Node 22/local Vitest 2.1.x selection through the native test command:

```bash
livespec test --feature <feature> --execution-command '<node22> <package>/node_modules/vitest/vitest.mjs run --root <package>' --execution-observation passed --report-adapter junit
```

Use `red` for a genuinely failed supported matcher. Observations retain test and matcher outcomes and always return `certified_acs=[]`; they require no acceptance mapping. Feature acceptance still requires its complete existing requirement evidence. A new official goal render gives the generic implementation task its explicit passed purpose; historical goal files retain their original interpretation.

The observer uses installed local dependencies and preserves governed configuration and selections. It supports built-in sequential matchers and explicitly awaited or returned `resolves`/`rejects` assertions. Bare expect, missing matcher evidence, unawaited async assertions (including Vitest auto-await), custom matchers, concurrent tests, direct Chai, unknown options and changed inputs cannot qualify. Runtime, dependencies, configuration, lock, hooks and captured artifacts are bound to the invocation. The shared command deadline includes preparation and cleanup; framework limits can only tighten it. This is cooperative local provenance, without a same-user JavaScript sandbox.

Async consumption requires both executed JavaScript syntax and actual consumption of the exact matcher thenable: direct `await`, explicit `return` or concise-arrow return in an inline callback of a bare, unshadowed Vitest `test()`/`it()` import. Import aliases are supported. Detached `.then()` and Promise assimilation never establish consumption. Async helper callbacks, hooks, registration modifiers, Promise compositions and returns inside `try/finally` remain unsupported; use a direct inline test assertion instead.
