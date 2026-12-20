# Complete review and progression

## Default delivery policy

Read [review led delivery](review-led-delivery.md) for standard feature work. It takes precedence over the certification, nested-goal, receipt, phase-stop and automatic review requirements below. Those sections describe explicitly requested historical diagnostics; they are not prerequisites of normal delivery. Checks keep their actual outcomes and the independent final review judges delivery.


## Goal review identity

<!-- @spec FR-001: One resolution of model and budget — .specs/features/093-configured-review-identity/spec.md#fr-001 -->
- Goal render, progression checks (`livespec validate --progression`) and `livespec delivery lane|review|revision` resolve the reviewer identity the same way: `--model` and `--review-max-chars` when given, else `review_model` and `review_max_chars` of `.specs/semantic/config.yaml` (`review_model` falls back to the first `review_reviewers` entry). When `review_model` names the actual reviewer, pass no `--model`; pass `--model=<actual-model>` (internally, in the goal flags and every child command) only when the configuration names none or another model.
- With no model from either source, every one of them stops with `review_model_required` (`goal render` and `livespec delivery lane|review` exit 2; a progression and `livespec delivery revision` exit 1): stop immediately with `BLOCKED at step 0 - prerequisite_unmet - review_model_required` and obtain the runtime model internally. The CLI refuses to save an unusable review-bearing goal. A budget outside 1000–200000 characters, configured or passed in goal flags or to `livespec delivery`, is refused with `review_max_chars_out_of_bounds`, never clamped (the `--review-max-chars` option of `livespec validate` and `livespec pipeline` also rejects values below 1000 itself). A configuration that cannot be read or parsed stops with `review_config_invalid`, even when `--model` is given.
- Deterministic commands and pre-configuration bootstrap without review tasks or documentary acceptance receipts need no model identity; existing immutable goals keep their original policy.
- Resolve an existing short feature slug only when exactly one confined feature directory matches. Review APIs and new existing-feature goals use that directory's actual numbered or historical identity for sources, qualified obligations and receipt paths. Explicit numbered requests remain exact; absent, ambiguous, linked or escaped owners fail closed without allocating a feature. Read the [existing-owner resolver](../validator/semantic/review_feature_scope.py). Existing immutable goals retain their bytes; consuming a historical short-bound review obligation resolves the actual owner without changing the contract or relaxing source, purpose, model or policy checks.


<!-- @spec FR-002: Shared native review protocol — .specs/features/078-requirement-evidence-integrity/spec.md#fr-002 -->
<!-- @spec FR-015: Shared progression authority — .specs/features/078-requirement-evidence-integrity/spec.md#fr-015 -->

Existing specify, plan, check, implement and refine workflows use this protocol internally; it adds no mandatory user command or document.

## Prepare and consume the actual review

```mermaid
flowchart LR
    A[Canonical sources and resolved model] --> B[Prepare complete bounded context]
    B --> C[Independent reviewer returns raw JSON]
    C --> D[Validate coverage, citations and identity]
    D --> E{Complete and ready?}
    E -- Yes --> F[Recheck shared progression]
    E -- No --> G[Report missing or conflicting scope]
```

- Resolve the actual reviewer model from the active runtime/configuration; never label an unknown provider default as a known model.
- Run the existing validation entry point, with `spec` for specification review or `plan` for plan review:

  ```bash
  livespec validate .specs/features/NNN-feature-name --prepare-review spec --model <resolved-model>
  ```

- Read the returned `prepared` (`PreparedReview`) and `response_schema` in full. Its exact section/requirement identities and batch prompts are authoritative. Dispatch each complete `batches[].prompt` to the independent native reviewer. Include the `ReviewResponse` JSON schema from **Read** [review_contract.py](../validator/semantic/review_contract.py). Do not trim text, omit sections or replace source obligations with a summary. Preparation errors or an indivisible over-budget section mean incomplete review.
- Reviewer returns one strict JSON response per batch: `batch_id`, exhaustive `reviewed_section_ids`, qualified requirement `conclusions`, `ambiguities`, `extra_scope`, grounded `findings`, `confidence`, and `synthesized_batch_ids`. Each requirement receives `covered`, `contradictory`, `missing` or `ambiguous`, rationale and exact citations. A missing behavior cites its source and searched plan sections, without inventing a plan quotation. Mark each `extra_scope` item `kind: technical` (a necessity of the chosen solution, such as an atomic write) or `business` (default: behavior the user did not ask for). A technical item with a justification counts as approved; unapproved business scope blocks. In a plan review, apply the native [minimal spec scope](minimal-spec-scope.md) rule: report every mechanism (cache, retry layer, telemetry, queue, flag, fallback) that traces to no FR, AC or constitution rule, as `business` unless it is a justified necessity of the chosen solution. An isolated qualitative word ("fast", "secure") without a quantified requirement is a non-critical ambiguity at most.
- For multiple batches, generate the final synthesis using `synthesis_prompt(prepared, raw_results)` from **Read** [review_receipts.py](../validator/semantic/review_receipts.py); preserve all batch IDs, obligations and unresolved contradictions. A fitting review needs one call; unchanged valid cache reuse needs none.
- Persist actual returned strings in a generated bundle `{"raw_results":["<actual batch JSON>"],"synthesis":null}`; for multiple batches, `synthesis` contains the actual synthesis JSON string. Never manufacture a PASS or conclusions from a prose summary. Ingest through the same validator as provider reviews:

  ```bash
  livespec validate .specs/features/NNN-feature-name --ingest-review <actual-bundle.json> --review-kind spec --model <resolved-model>
  ```

- Read the returned receipt and diagnostics. `complete` means exhaustive valid grounding; `ready` additionally requires no blocker: every conclusion `covered`, or `ambiguous` with only non-critical or resolved ambiguities; no unresolved critical ambiguity, blocking finding or unapproved business scope. Warnings, info findings, non-critical ambiguities and accepted technical scope never block: spec and plan ingestion return them in `carry_over`, to address in the next phase (the plan, then the implementation). Ingestion also returns `round` and `round_cap_reached`: the initial review and at most two correction rounds of distinct normative states; at the third blocked round stop and hand the remaining blockers to the maintainer. Missing, partial, malformed or stale review cannot establish readiness. Return the actual receipt path with the phase result.
- A spec review may carry the optional `qe_assessment` (`criticality` Low, Medium or High, `justification`, exact `citations`) in a batch or the synthesis response; the receipt keeps the highest criticality. The delivery lane reads it to raise the criticality, or to contest a High that the reviewed spec declared, never the blast radius (feature 086).
<!-- @spec FR-006: Stable reviews and spec revisions — .specs/features/089-stable-review-identity/spec.md#fr-006 -->
- **Stable spec and plan reviews (feature 089).** A spec or plan receipt stores the context it reviewed. It stays current while the requirement projection of the feature spec (the Functional Requirements and Acceptance Criteria sections, lines and table rows starting with an FR or AC id, and Gherkin blocks, ignoring emphasis and spacing), the FR, AC and SC ids under review and every other normative source keep the same content: an edge case, Quality Engineering, scope or formatting edit does not make it stale, and neither does a different review budget. The model and the policy, schema and prompt versions still count. Acceptance, mapping and delivery reviews stay strict. A receipt without a stored context is compared strictly; the stored context names the role of every source, so an empty linked document keeps the stable comparison (feature 094); a stored context that does not prepare again to the receipt's context hash is stale.
- **Spec revision during implementation (feature 089).** To change requirements while implementing, run `livespec delivery revision open --feature <slug>` while the spec and plan reviews are current: it records them in `.reviews/spec-revision.json`. Then revise the spec and plan as often as needed; the `implement` and `test` progressions keep accepting the recorded reviews, while completion and `livespec delivery review verify` are refused with `spec_revision_open`. At the end, review the revised spec and plan once, then `livespec delivery revision close --feature <slug>` (refused with `spec_review_not_current` or `plan_review_not_current` until both are current). `livespec delivery revision status` prints the open record. A receipt written before feature 089 has no stored context: review again before opening. <!-- @spec FR-003: Verified revision record — .specs/features/094-verified-review-continuity/spec.md#fr-003 -->
  Commit the reviewed sources before opening: the record names the HEAD commit and `open` is refused with `spec_revision_uncommitted` when the reviewed sources at that commit differ in their requirements, or with `spec_revision_unverified` outside git (feature 094). The `implement` and `test` progressions accept a recorded receipt only while that commit (a full object id) is an ancestor of HEAD and the review prepared from that commit's tree, as a real opening would prepare it, has the receipt's sources, roles and stable identity; otherwise they are refused with `spec_revision_unverified`, so a hand-written record proves nothing a real opening would not. The tree is written from raw objects and never outside its temporary directory: committed attributes that transform checkouts (`ident`, smudge or LFS filters) make `open` refuse, and crafted symlinks that would escape the tree refuse the record. Deleting the record restores the strict rules, and the `complete` progression and `livespec delivery review verify` always require current reviews.
- Generated `.reviews/spec.json` and `.reviews/plan.json` are disposable caches, not a second source of truth. For cache reuse (not for currency, described above): source/dependency, reviewer model, prompt/schema/policy changes invalidate reuse. Only the explicitly normalized selected spec/plan lifecycle metadata is excluded from normative identity; changed requirement meaning always invalidates it. Preserve archived raw source identity and historical verdicts.
- When explicitly verifying accepted historical UI obligations, preserve the bound snapshot, result and cumulative certification scope. For ordinary delivery, inspect the matched captures required by [the approved reference procedure](review-led-delivery.md#approved-mockup-fidelity).

### Discover source dependencies

- Discover genuine inline, reference-style and table Markdown links with the existing Markdown parser. Fenced/indented code, inline code, escaped literals and HTML remain in the exact submitted source bytes; illustrative link syntax inside them creates no dependency edge.
- A genuine local `.md` link defaults to a normative referenced contract: load its full bytes, recursively resolve its genuine links, retain qualified obligations and fail closed on missing, external or outside-project contracts. A URL fragment conservatively retains the full target document; it never hides later obligations. Cycles terminate and the existing 128-source bound reports incomplete inventory.
- Adjacent `Inspect [source](...)`, `Informative: [source](...)` or `Non-normative: [source](...)` wording declares context. Load a local inspected document entirely with exact hashes/sections, without importing its internal documentation graph or descriptive FR/AC IDs as normative obligations. Explicit informative external links remain in submitted text without asserting that the external contract was read. Mandatory wording (`must`, `shall`, `required`, `read`) in the same sentence preserves normative authority.
- A later normative edge promotes an already inspected context source and traverses its full contract closure. Canonical spec, plan, constitution, project and stack roles never become descriptive context. Context byte changes invalidate reuse through the same governed identity.
- Operational review budgets are explicit. A separately prepared assertion-mapping review retains its own schema-supported budget and identity; it cannot relabel or replace a feature spec/plan review budget.

## Clarification without lost questions

- Step 5.9 of specify collects deterministic candidates; reconcile them with the completed current spec review before planning. Use `collect_clarification_inventory` from **Read** [clarify_inventory.py](../validator/clarify_inventory.py), passing `prepare_feature_review(project_root, feature, "spec", model)` and its current receipt path. Preserve `inventory`; `presented` is only a slice of at most five unresolved items.
- Reuse approved-context resolutions and accepted decisions; ask only for unresolved observable business choices. French and English vague qualities need relevant metrics; an unrelated number is insufficient. Presentation limits never discard the sixth critical question. Automatic execution blocks while any critical decision or required review remains unresolved.
- Record an accepted answer using `persist_clarification_decision` from **Read** [clarify_decisions.py](../validator/clarify_decisions.py), then update affected normative wording in place. Preserve FR/AC/SC IDs. Recollect after each write; stale question objects are rejected. Revalidate the spec and refresh only the affected review before progression. Use the existing Clarifications section, not an additional user ledger.

## Shared gate at direct and nested boundaries

```bash
livespec validate .specs/features/NNN-feature-name --progression plan --model <resolved-model>
livespec validate .specs/features/NNN-feature-name --progression implement --model <resolved-model>
```

- Before writing a plan, require current clarification readiness. Before application code, require current Clarify and Analyze readiness. Pipeline update/next and direct commands use the same source-backed authority; absence of pipeline metadata does not waive it. Failed gates leave the phase incomplete; no automatic jump or interactive override can certify a contradiction.
- Analyze stays read-only and reports structural reference coverage separately from semantic readiness. `livespec validate <feature-dir> --pre-impl --structural-only` is diagnostic only and cannot authorize implementation. Ordinary `--pre-impl` consumes the current complete plan review and blocks missing/stale/contradictory coverage.
- `--no-review` permits producing an explicitly unreviewed draft only. It cannot satisfy a current mandatory review or progression gate. A human-readable review report remains useful but cannot substitute for its validated raw result.

## Documentary acceptance

- A resolved execution task with `ac-scope:feature`, excluding RED, freezes the full acceptance inventory by default. A coordinator explicitly declaring `ac-binding:reviewed-spec` instead binds the complete current independently reviewed spec, allowing its creation after goal compilation. Submit `spec_review_receipt_path` for a complete ready spec-kind review with the contract's model/budget, together with the receipt kinds required by the current canonical AC inventory. Missing/stale review, empty inventory and uncovered criteria block proof, archive and archive-read. Existing contracts without this declaration keep their frozen inventory.
- AC declarations default to execution; `**Evidence:** review` requires explicit `**Review inputs:**` links. Unknown/conflicting types block.
- Within the existing review work, prepare with `livespec validate <feature-dir> --prepare-review acceptance --model <actual-model>` and ingest actual raw output with `--ingest-review <bundle.json> --review-kind acceptance` and the same model/budget. Attach `acceptance_review_receipt_path` for final acceptance; also attach the runtime receipt whenever any AC declares execution. A nonempty all-review inventory needs no execution receipt. Its complete current acceptance review, and the current spec review when `reviewed-spec` is bound, remain mandatory. Empty/invalid inventories block; separate success criteria, actual checks and remote delivery evidence remain required. No documentary AC enters runtime `certified_acs`.
- Generic execution tasks and RED/GREEN observations keep their independent execution-receipt requirements; the all-review exception is limited to final feature acceptance.
- Policy2 proof, terminal acceptance archive and archive read enforce the same conjunction using the immutable contract. Preparation retains its individual scope; policy1 and historical contracts retain their versioned interpretation.

## Validation scope in review

<!-- @spec FR-006: Review proportionality — .specs/features/095-test-time-budgets/spec.md#fr-006 -->
Apply [necessary validation](minimal-spec-scope.md#necessary-validation) when reviewing plans and tests. Judge the distinct behavior/risk each test proves, reuse existing sufficient proof, and require a real scale requirement before making a capacity counterexample blocking. Do not request duplicate cases, exhaustive matrices or repeat passing suites without a concrete unresolved concern. Check minimum volume, configurations and lifecycle budgets for expensive proof.
