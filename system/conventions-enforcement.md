<!-- @spec(FR-003) -->

# Conventions Enforcement

> Historical reference for the blocking conventions pipeline introduced by features 061–065. For current delivery, read [the conventions review procedure](review-led-delivery.md#conventions-in-plan-and-final-reviews). Run any retained certification only within its explicit diagnostic scope.

## Architecture: Three Engines

| Engine | Scope | Source | Output | Blocks |
|---|---|---|---|---|
| Engine A: Deterministic subprocess | Repo code and config | `.specs/conventions-gates.yaml` command groups and builtins | conventions receipt + `debt.json` | Yes, when deterministic gates fail |
| Engine B: Visual receipt | Runtime/design evidence | visual-gate receipts and Penflow/design registry artifacts | verified visual evidence receipt | Yes, for visual commands and visual features |
| Engine C: Layer 4 LLM review | Semantic convention review | compiled conventions rulebook + waivers | semantic verdict and violations | Yes, when blocking semantic rules fail |

Engine A is the default path for code conventions. It runs declared lint,
format, and typecheck subprocesses plus built-in deterministic checks.
Engine B proves visual evidence separately because screenshots and design
contracts need receipt integrity. Engine C handles rules that cannot be
deterministically checked and requires a configured LLM provider when blocking
rules exist.

## Gates And Rulebook Schemas

### `conventions-gates.yaml`

The gates file lives at `.specs/conventions-gates.yaml` and owns deterministic
enforcement:

- `generated_from.constitution` and `constitution_sha256` bind gates to the project constitution.
- `commands.lint`, `commands.format`, and `commands.typecheck` declare subprocesses plus optional version and config requirements.
- `builtin.max_file_lines` and `builtin.max_function_lines` define target and blocking limits.
- `coverage` declares which language families are covered.
- `exclusions` protects generated, cached, or intentionally ignored paths.
- `scope: repo` means receipts are repo-wide, not feature-local.

### `conventions-rules.yaml`

The compiled semantic rulebook is stored as
`.specs/conventions-rulebook.yaml`. Older docs may call it
`conventions-rules.yaml`; the active file is the rulebook YAML.

- `sources` records every convention source and hash.
- `rules` contains enforceable semantic rules, including `blocking: true` where violations block.
- `unenforceable` explains source rules that cannot run in Engine C.
- `waivers` records temporary false-positive exemptions with expiry and optional path scope.

### `source_manifest`

`livespec conventions verify --json` emits `source_manifest` for old v1-gates
projects and new v2-gates projects. The manifest is built from the ai-ressources
root resolved as described in the README section
[ai-ressources location (`AIRESOURCES`)](../README.md#ai-ressources-location-airesources)
(the `AIRESOURCES` variable first, then the recorded `.conventions/` path). When no
root resolves, the manifest is empty, `ai_resources_root` is `""` and
`resolution_error` carries the error. Otherwise it reports:

- total, classified, unclassified, and excluded AI-res/ARS convention sources.
- per-source domains, languages, support status, and support reason.
- explicit exclusion reasons for non-convention sources.
- a language/domain matrix used by auditors to prove full corpus coverage.

## Human Operations

| Operation | Command / Action | Notes |
|---|---|---|
| Constitution change | `livespec conventions gates init --force` | Rebuild gates so the recorded constitution hash matches `.specs/constitution.md`. |
| `ai-ressources` change | `livespec conventions compile --force` | Recompile the semantic rulebook after reviewing changed source conventions. |
| False-positive waiver | Edit `.specs/conventions-rulebook.yaml` waiver entry | Include rule id, reason, expiry, and path scope when possible. |
| Linter config missing | `livespec conventions scaffold --apply` | Writes supported linter templates without overwriting existing configs unless sync is requested. |
| Add a language | Extend gates commands and coverage | Add command adapter coverage before making the language blocking. |
| Deblock dirty project | `livespec conventions verify --report` then `/spec-fix --conventions`; record accepted debt with `livespec conventions verify --feature repo --write-baseline` | Burn down worst-first. The versioned `.specs/conventions/baseline.json` keeps existing debt visible (`baselined_violations`) while any new repo-scope violation still fails. |

## Anti-Bypass Locks

| # | Lock | Enforcement |
|---|---|---|
| 1 | Repo-scope receipt | `livespec conventions verify --feature repo` must PASS for implement/test/fix success: no new error versus the versioned baseline (feature 082). |
| 2 | Receipt artifacts | Run artifacts store conventions receipt paths for verification. |
| 3 | Verify-output rule | Expectations require `receipt_verdict` when conventions gates exist. |
| 4 | Goal contracts | `conventions_receipt_path` is required for implementation commands. |
| 5 | Supervisor diff guard | Protected convention files, including `.specs/conventions/baseline.json`, cannot change inside a worker pipeline. |
| 6 | Base hash guard | Supervisor compares base gates/rulebook hashes before accepting output. |
| 7 | Fresh supervisor run | Supervisor reruns conventions verify instead of trusting worker declarations. |
| 8 | R7 coherence | Coherence rules detect stale gates/rulebook sources and hash drift. |
| 9 | Waiver expiry | Semantic waivers are explicit, scoped, and temporary. |
| 10 | Ratchet, not exemption | Existing debt is reported separately and can only be recorded by an explicit, reviewed `--write-baseline`; receipts bind the baseline hash; new violations always block. |

## CLI Reference

| Command | Purpose |
|---|---|
| `livespec conventions gates init --force` | Generate or refresh deterministic gates from constitution and stack. |
| `livespec conventions compile --force` | Compile the semantic rulebook from `.conventions/` sources. |
| `livespec conventions scaffold --apply` | Write supported linter config templates from gates limits. |
| `livespec conventions verify --report` | Run conventions gates and write debt/report artifacts. |
| `livespec conventions verify --json --feature <slug> [--run-id <id>]` | Run conventions gates, emit `source_manifest`, and write a project-local receipt under `.specs/conventions/runs/`. Use `--feature repo` for repo-scope goal proof; repo scope compares against `.specs/conventions/baseline.json` when present (an invalid file is BLOCKED `baseline_invalid`). Feature scope never uses the baseline. |
| `livespec conventions verify --feature repo --write-baseline` | Record current repo-scope errors as the baseline (deterministic, no timestamp), report recorded/added/removed, then evaluate; refused when verification is BLOCKED or with a feature slug. |
| `livespec conventions supervisor-gate --base-ref <ref> --head-ref <ref>` | Run supervisor-only diff/hash/freshness locks. |
| `/spec-fix --conventions` | Burn down conventions debt worst-first and require no new violations. |

## Pipeline Rule

Before any `PHASE_RESULT: OK` for implement, test, or fix, the repo-scope
conventions receipt must be `PASS`. Commands that need repo-scope proof call
`livespec conventions verify --json --feature repo`; `verify --json` without
`--feature` remains a compatibility path and does not emit a receipt. At repo
scope, `PASS` means no new error versus the versioned baseline; recorded debt
stays listed under `baselined_violations`. Pre-existing debt never justifies
skipping the receipt, editing the baseline inside a pipeline or downgrading a
failed conventions gate.

Detector fixtures under `tests/fixtures/conventions_ast/` are not scanned;
shared ARS family matches yield one violation carrying `rule_ids`; framework
rules (Next.js, React, Remotion, Tailwind, ...) apply only to files showing that
framework's evidence (feature 082).
