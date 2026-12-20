<!-- LiveSpec traceability anchors -->
<!-- @spec(FR-019) -->

# LiveSpec — User-Level Integrations (Level 0)

> Markdown instructions in `~/.config/livespec/*.md` that LiveSpec injects
> into the context of selected commands. **Read** [`hooks.md`](hooks.md) for
> the resolution algorithm. **Read** [`spec-system.md`](spec-system.md) for the
> framework overview.

---

## Concept

Two extension surfaces live under `~/.config/livespec/`:

| Path | Content | Consumed by |
|------|---------|-------------|
| `~/.config/livespec/provider.py` | Python callable (LLM routing) | LiveSpec runtime via `import` |
| `~/.config/livespec/<name>.md` | Markdown instructions | LLM orchestrator at the right hook event |

This document covers the **Markdown** pattern only. The two surfaces are
complementary and decoupled — installing or removing one does not affect
the other.

The LiveSpec core is **tool-agnostic**: it never hard-codes the name of
any specific integration. The presence (or absence) of any `*.md` file
is the only signal.

Native Quality Engineering Analysis is not a user-level integration. **Read** [`qe-analysis.md`](qe-analysis.md) for the built-in QE contract automatically embedded by `livespec goal render` for `spec-specify`, `spec-plan`, and `spec-test`. Markdown integrations can add personal or team guidance, but they are extension-only and are not required for the native QE task.

---

## Location

```
~/.config/livespec/
├── provider.py          (existing — Python callable)
└── <integration>.md     (this pattern — markdown instructions, optional)
```

Multiple integration files may coexist (e.g. `mockups.md`, `compliance.md`).
Each file targets one or more commands via its frontmatter.

---

## Frontmatter schema

The file MUST open with a YAML frontmatter block (delimited by `---` on
the very first line). Comments inside the frontmatter (`#`-prefixed lines)
are tolerated.

```yaml
---
integration: <name>            # REQUIRED — logical name, non-empty string
commands: [<cmd>, ...]         # REQUIRED — non-empty list of command names
phase: before | after          # default: before
mode: extend | override        # default: extend
order: <int>                   # default: 100 — lower = injected earlier
---

<markdown body — injected as-is, with template variables resolved>
```

### Single eligibility rule

A file is treated as an integration **if and only if** its frontmatter
contains BOTH the `integration:` key AND the `commands:` key.

| Case | Behavior |
|------|----------|
| No frontmatter at all | **Silently ignored** (free notes tolerated) |
| Frontmatter, missing `integration:` | **Silently ignored** |
| Frontmatter, missing `commands:` | **Silently ignored** |
| Frontmatter, both keys present, well-formed | **Used** |
| Frontmatter, both keys, but malformed (unknown command, invalid mode/types, broken YAML) | **Single stderr warning + skipped** |

A file that declares itself an integration is *engaged* — any malformation
is signalled exactly once on stderr.

### Valid commands

The canonical command set is the contents of `.agent-sync/skills/spec-*` in
the LiveSpec repo. There is no other allowlist: adding a new skill directory
with `SKILL.md` and `expectations.md` automatically makes it a valid target.
See `validator.integrations.valid_command_names()`.

---

## Resolution order

For a given event `(before|after)-<cmd>`, the chain is:

```
Level 0: ~/.config/livespec/*.md         (Level 0 — integrations, sorted)
  ↓
Level 1: ~/.claude/livespec/hooks/...    (Global)
  ↓
Level 2: .specs/hooks/...                (Project)
  ↓
Level 3: .specs/hooks/*.local.md         (Personal)
```

Within Level 0, files are sorted by `(order ASC, basename ASC)`.

### Override scope (bounded)

| `mode:` location | Effect |
|------------------|--------|
| `override` on a Level 0 file | All other Level 0 files for this event are discarded. **Levels 1/2/3 are NOT affected.** |
| `override` on a Level 3 (`.local.md`) hook | Levels 1 and 2 are skipped. **Level 0 is NOT affected.** |

Two `mode: override` integrations targeting the same event raise an
explicit error — `Multiple override integrations for event <before|after>-<cmd>`.

### Dedup

Two integration files declaring the same `(name, sorted(commands), phase)`
triple raise an error at discovery time — silent shadowing is refused.

---

## Template variables

The same variables as `system/hooks.md` are substituted in the body:

| Variable | Source |
|----------|--------|
| `{{command}}` | The invoked command (always resolved) |
| `{{feature_name}}` | Feature slug (when CLI is called with `--feature`) |
| `{{feature_number}}` | First 3 digits of the slug (zero-padded), if the slug matches `^\d{3}-` |
| `{{feature_path}}` | `.specs/features/<slug>/` |
| `{{stack}}` | Read from `.specs/stacks/_default.md` (best effort) |
| `{{project_name}}` | Read from `.specs/project.md` or `cwd().name` (always resolved) |

**Unresolved variables stay literal in the output** — no warning, no
error. This is intentional (`system/hooks.md` § Template Variables): a
hook can be re-used outside a feature context without crashing.

### `{{feature_number}}` literal pass-through

When `--feature` is provided but the slug does not match `^\d{3}-`
(e.g. test fixtures, legacy slugs), `{{feature_number}}` is left literal.
No warning is emitted — the responsibility of slug validation lies with
the command or phase invoking the resolver, using the target project root.

---

## Runtime injection

Run from the target project's root using its selected LiveSpec runtime. In a write-enabled command or phase that supports hooks, resolve once at each applicable `before` or `after` boundary. Use the actual command name without the `spec-` prefix, and include `--feature <slug>` when the feature identity is known.

```bash
livespec hooks resolve --event before --command specify
livespec hooks resolve --event before --command plan --feature <slug>
```

Apply the rendered text as instructions within the current authorization. The resolver prints the L0–L3 chain. Empty output means nothing applies. Report an actual resolver error with its effect. Discovery and read-only previews may inspect resolved text without running its actions. Review [the hook rules](hooks.md) for precedence.

```bash
livespec integrations list
```

## Chained and resumed invocations

Use the effective phase name for both inline and delegated phases. The executor resolves and applies each boundary by default. If the parent resolves a boundary, pass the target root, rendered context and whether the instructions have already been applied. Apply them once through the responsible executor. Retain consumed boundaries in in-flight and resumed work context. A fresh phase intentionally started after a scope or input change uses the current configuration.

A configuration naming `[specify, plan]` applies to those phases when they actually run, including inside `spec-feature` or `spec-ship`. Reusing an already completed phase does not trigger its hooks again. List `feature` to select the outer boundary explicitly. When a design action is applicable to both phases, reuse the existing approved artifact or a current draft rather than generating it twice.

A local file can describe manual export, a project command or an installed skill selected by the user. An unavailable tool or unreadable reference stays visible as a finding. For prior configurations that invoke `/mockup-factory`, keep the explicit integration file and use that skill only on hosts where the user installed and authorized it.

---

## Disable / remove an integration

Removing or renaming the file in `~/.config/livespec/` is enough — there
is no cache, no daemon, no registry. The next command invocation sees an
empty Level 0 and behaves exactly as before installing the integration.

---

## Examples

### Minimal — inject before `plan` only

```markdown
---
integration: domain-rules
commands: [plan]
---

When planning, always include a "Compliance" section listing PCI-DSS hooks.
```

### Targeting multiple phases

```markdown
---
integration: mockups
commands: [specify, plan]
order: 50
---

Read the feature’s design inventory. If a design is required and missing, prepare the requested states in the configured channel and record pending approval. Reuse an approved export that covers the state and profile.
```

### `after` hook with template variables

```markdown
---
integration: changelog-reminder
commands: [implement]
phase: after
---

Feature `{{feature_name}}` is implemented. Remember to update CHANGELOG.md
under the **Unreleased** section.
```

---

## Differences with `~/.config/livespec/provider.py`

| | `provider.py` | `<name>.md` |
|--|---------------|-------------|
| Type | Python module (callable) | Markdown text |
| Loaded by | LiveSpec runtime (Python `import`) | LLM orchestrator via `livespec hooks resolve` |
| Purpose | Override LLM routing (e.g. local model) | Inject prompt context at hook events |
| Required keys | `call_llm(...)` function | YAML frontmatter `integration:` + `commands:` |

The two are entirely independent — installing one has no effect on the
other.

---

## Adding a new subagent spawn site

If a new `.agent-sync/skills/spec-*/SKILL.md` adds a subagent spawn, its prompt
template MUST propagate the current LiveSpec `project_root`, set child
`cwd`/working directory to that root (or prompt `cd <project_root>` + **Read**
[`../.specs/spec-system.md`](../.specs/spec-system.md) when no native cwd field
exists), and prepend a synthetic `/spec-<subcmd>` header so the subagent's
anti-drift directive resolves the correct command name. This is enforced by
`tests/test_pipeline_chained_resolution.py` and command audit.

---

*LiveSpec Integrations v1.0 — see `.agent-sync/skills/spec-hooks/SKILL.md` for the diagnostic UX.*
