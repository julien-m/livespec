# Feature122: verify retained historical certification contracts.
# LiveSpec traceability anchors
# @spec(AC-001)
# @spec(AC-002)
# @spec(AC-003)
# @spec(AC-004)
# @spec(AC-005)
# @spec(AC-006)
# @spec(AC-007)
# @spec(AC-008)
# @spec(AC-010)
# @spec(AC-011)
# @spec(AC-012)
# @spec(AC-013)

"""Command documentation tests for the Penflow UI contract integration."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def _bootstrap_text(command: str, label: str) -> str:
    """Read the wrapper and the operational reference it actually directs agents to."""
    skill = ROOT / ".agent-sync" / "skills" / command / "SKILL.md"
    wrapper = skill.read_text(encoding="utf-8")
    reference = wrapper.split(f"[{label}](", 1)[1].split(")", 1)[0].split("#", 1)[0]
    return wrapper + (skill.parent / reference).read_text(encoding="utf-8")


def test_system_penflow_contract_doc_exists() -> None:
    body = _read("system/testing/penflow-contract.md")

    assert "Penflow Contract Verdict: READY | PASS | FAIL | BLOCKED | ABSENT" in body
    assert "penflow/semantic-ui-tree.json" in body
    assert "penflow/ui.pen is the only allowed `.pen` file" in body
    assert "duplicate `.pen`" in body
    assert "top-level `verdict`" in body
    assert "--require-actual" in body
    assert "runtime_comparison: BLOCKED" in body
    assert "screenshots remain visual regression gates" in body
    assert ".specs/design/ui.pen" not in body
    assert ".specs/features/<feature_slug>/design/ui.pen" not in body
    assert "ui.enriched.pen" not in body
    assert ".specs/design/screens/<feature_slug>/" in body
    assert ".specs/design/baselines/<feature_slug>/" in body
    assert "Mockup Factory Validation" in body
    assert "--require-mockup-validation" in body
    assert ".mockup-validation/visual-evidence/manifest.json" in body
    assert "status: PASS" in body


def test_spec_init_keeps_penflow_bootstrap_explicit_and_historical() -> None:
    body = _bootstrap_text("spec-init", "installation details")
    archive = _read(".agent-sync/skills/spec-init/certification.md")
    bootstrap_command = (
        "livespec penflow-contract bootstrap --project . --source "
        "<brainstorm-project>/handoff/penflow"
    )
    assert "explicitly requested historical diagnostic" in body
    before_import, import_section = body.split("### Optional historical workspace import")
    assert bootstrap_command not in before_import
    assert import_section.index("When the user explicitly selects a Penflow import") < (
        import_section.index(bootstrap_command)
    )
    assert bootstrap_command in archive
    assert "<brainstorm-project>/penflow" in archive
    assert "state: absent" in archive
    assert "preserve the existing workspace" in archive


def test_spec_init_documents_handoff_livespec_brainstorm_inputs() -> None:
    body = _bootstrap_text("spec-init", "installation details")
    expectations = _read(".agent-sync/skills/spec-init/expectations.md")

    assert "handoff/livespec/project-profile.md" in body
    assert "handoff/livespec/*.md" in body
    assert "handoff/livespec/mockups/" in body
    assert "handoff/livespec/theme.css" in body
    assert "legacy `.brainstorm/project-profile.md`" in body
    assert "`penflow/` when `handoff/penflow/` or legacy `penflow/` exists" in expectations


def test_spec_refresh_from_brainstorm_resolves_handoff_lifecycle_first() -> None:
    body = _read(".agent-sync/skills/spec-refresh-from-brainstorm/SKILL.md")
    expectations = _read(".agent-sync/skills/spec-refresh-from-brainstorm/expectations.md")

    assert "brainstorm/handoff/livespec/lifecycle/" in body
    assert "brainstorm/lifecycle/" in body
    assert "canonical lifecycle wins" in body
    assert "brainstorm/handoff/livespec/lifecycle/log.ndjson" in expectations


def test_spec_init_requires_post_sync_command_asset_verification() -> None:
    body = _bootstrap_text("spec-init", "installation details")

    assert "Step 3.12 — Sync Agent Assets" in body
    assert "post-sync verification against the actual source inventory" in body
    assert "never announce those assets installed" in body
    assert ".specs/.livespec-path" in body
    assert ".agent-sync.local/skills/spec-feature" in body
    assert ".claude/skills/spec-feature" in body
    assert ".agents/skills/spec-feature" in body
    assert ".codex/agents/livespec-verifier.toml" in body
    assert "Unknown command: /spec-feature" in body
    assert "every source `spec-*` skill and `source-command-cli`" in body
    assert "reject escaping writes" in body


def test_spec_init_from_code_autonomous_prompt_is_bounded_noninteractive() -> None:
    body = _bootstrap_text("spec-init", "installation details")

    assert "Non-Interactive Autonomous From-Code Mode" in body
    assert "Normalize aliases and autonomous intent to `--from-code --auto`" in body
    assert "use supported manifests and real code only" in body
    assert "Retain Unknown business fields" in body
    assert "No inherited goal, semantic receipt, plan review or certification restart" in body
    assert "--verify-only" in body
    assert "300 seconds" in body
    assert "same finite deadline" in body
    assert "INIT_ARGS+=(--force)" in body
    assert "INIT_ARGS+=(--dry-run)" in body
    assert '"$TARGET_DIR"' in body
    assert "rejects unsupported `--deep`, `--stack`" in body
    assert "it neither launches a model nor executes Markdown hooks" in body
    _assert_historical_init_closure()


def _assert_historical_init_closure() -> None:
    historical = _bootstrap_text("spec-init", "the former certification workflow")
    assert "Proceed autonomously" in historical
    assert "Normalize autonomous intent to `--from-code --auto` at Step 0" in historical
    assert (
        "interviews, inferred business defaults and stack confirmation belong to `init-interactive`"
        in historical
    )
    assert "only this full goal closure completes `/spec-init`" in historical
    assert "Autonomous from-code: enabled" in historical


def test_spec_init_expectations_require_autonomous_from_code_completion() -> None:
    body = _read(".agent-sync/skills/spec-init/expectations.md")

    assert "Autonomous from-code" in body
    assert "supported hybrid/web/Python/Cargo" in body
    assert "300 seconds" in body
    assert "one finite deadline" in body
    assert "no budget resets between calls" in body
    assert "authentic goal evidence and archive remain required" in body
    assert "Autonomous from-code: enabled" in body


def test_visual_feature_pipeline_requires_forward_penflow_generation() -> None:
    feature = _read(".agent-sync/skills/spec-feature/certification.md")
    specify = _read(".agent-sync/skills/spec-specify/certification.md")
    plan = _read(".agent-sync/skills/spec-plan/certification.md")
    implement = _read(".agent-sync/skills/spec-implement/certification.md")

    for body in (feature, specify, plan, implement):
        assert "From-Scratch Penflow Forward Contract" in body
        assert "penflow validate-flow-specs penflow/flow-ui-contract --json" in body
        assert (
            "penflow export-semantic-tree penflow/flow-ui-contract --out "
            "penflow/semantic-ui-tree.json --json"
        ) in body
        assert (
            "penflow draft-pen-from-tree penflow/semantic-ui-tree.json --out penflow/ui.pen --json"
        ) in body
        assert "penflow validate-pen penflow/ui.pen --json" in body
        assert (
            "penflow export-expected penflow/ui.pen --out penflow/expected-ui-tree.json --json"
        ) in body
        assert (
            "penflow code-ir --from-context penflow/ui.pen --semantic-tree "
            "penflow/semantic-ui-tree.json"
        ) in body
        assert "penflow/code-ir.json" in body
        assert "livespec penflow-contract status --project . --target web-desktop --json" in body
        assert "BLOCKED" in body


def test_spec_feature_blocks_specify_until_penflow_preparation_ready() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "Phase 0.5 is a synchronous hard gate" in body
    assert (
        "When a feature description is provided → resolve slug, initialize pipeline, "
        "then run Phase 0.5"
    ) in body
    assert "proceed to Phase 1 as before" not in body
    assert "Do not mark Specify `In Progress`" in body
    assert "do not spawn Specify" in body
    assert (
        "until `livespec penflow-contract status --project . --target web-desktop "
        "--require-design-registry --require-mockup-validation --feature NNN-feature-name --json` "
        "returns non-certifying `READY`"
    ) in body


def test_spec_feature_initializes_pipeline_with_atomic_flags_and_description() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert (
        'livespec pipeline init --feature NNN-feature-name --description "<original feature '
        'description>" --flags "<normalized active flags>"'
    ) in body
    assert "Do not write `pipeline.md` by hand" in body
    assert "preserve `--auto --mono` exactly" in body


def test_spec_feature_phase_35_requires_runtime_penflow_evidence_before_done() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "Phase 3.5 Runtime Evidence Gate" in body
    assert (
        "Do not run `livespec pipeline update --feature NNN-feature-name --phase test "
        "--status done`"
    ) in body
    assert "penflow/actual-ui-tree.json" in body
    assert "penflow/compare-report.json" in body
    assert "penflow/compare-report.md" in body
    assert "current C51 implementation certification" in body
    assert "`certified: true`" in body
    assert "it never replaces C51 validation" in body
    assert "only after complete required coverage and current certification" in body
    assert "extra.runner_build_manifest" in body
    assert "extra.penflow_validation_path" in body
    assert "returns non-certifying `READY`" in body
    assert "real browser at `1440x900`" in body
    assert "before emitting `PHASE_RESULT: OK`" in body


def test_spec_test_documents_web_runtime_adapter_for_actual_ui_tree() -> None:
    body = _read(".agent-sync/skills/spec-test/certification.md")

    assert "Web Runtime Adapter" in body
    assert "real browser at `1440x900`" in body
    assert "write `penflow/actual-ui-tree.json`" in body
    assert "capture screenshots" in body
    assert "data-semantic-id" in body
    assert "penflow validate-actual penflow/actual-ui-tree.json --schema --json" in body
    assert "penflow compare-tree penflow/expected-ui-tree.json penflow/actual-ui-tree.json" in body
    assert "Do not mark `/spec-test` successful" in body
    assert "current C51 implementation certification" in body
    assert "certified: true" in body
    assert "--required-profile implementation --build-manifest" in body
    runtime = (
        body[body.index("### Web Runtime Adapter") :] if "### Web Runtime Adapter" in body else body
    )
    assert runtime.index("penflow run --target penflow --profile implementation") < runtime.index(
        "livespec penflow-contract status --project . --required-profile implementation"
    )
    assert (
        "--require-design-registry --require-mockup-validation --feature <feature_slug> --json"
        in body
    )


def test_visual_feature_pipeline_loads_design_conventions_before_ui_work() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "Convention Gate" in body
    assert "livespec conventions refresh --repo . --full" in body
    assert "before generating `flow-ui-contract`" in body
    assert "design-tokens" in body
    assert "design-components" in body
    assert "design-views" in body
    assert "design-quality" in body
    assert "before `penflow draft-pen-from-tree`" in body
    assert "before implementation and tests" in body
    assert "Set to `NONE` only if refresh fails" in body


def test_visual_feature_pipeline_requires_feature_local_design_proofs() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert ".specs/features/<feature_slug>/design/flow-ui-contract/" in body
    assert ".specs/features/<feature_slug>/design/ui.pen" not in body
    assert ".specs/features/<feature_slug>/design/validation/" in body
    assert "Root `penflow/` owns the canonical Penflow/Pencil source" in body
    assert "Do not continue to code against a bad mockup" in body


def test_spec_migrate_documents_planner_and_penflow_backfill_metadata() -> None:
    body = _bootstrap_text("spec-migrate", "the migration procedure")
    migration = _read("migrations/17/migrate.md")

    assert "livespec migrate plan --project <project> --livespec <resolved-source> --json" in body
    assert "Execute only planned migrations in order" in body
    assert "invalid_restore_points" in body
    assert "supersedes" in body
    assert "replaces_when_unapplied" in body
    assert "invalidates_restore_points" in body
    assert "RUN migrate-penflow-backfill.py" in migration
    assert "SET_VERSION 17" in migration


def test_visual_feature_pipeline_promotes_penflow_to_global_design_registry() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")
    expectations = _read(".agent-sync/skills/spec-feature/expectations.md")

    for text in (body, expectations):
        assert "Global LiveSpec Design Registry" in text
        assert ".specs/design/ui.pen" not in text
        assert ".specs/features/<feature_slug>/design/ui.pen" not in text
        assert "ui.enriched.pen" not in text
        assert ".specs/design/screens/<feature_slug>/" in text
        assert ".specs/design/baselines/<feature_slug>/" in text
        assert ".specs/design/screens/index.md" in text
        assert ".specs/design/changelog.md" in text

    assert "BLOCKED at step 0.5 - design_registry_sync_failed" in body
    assert "Mockups missing for Penflow UI feature" in body


def test_spec_feature_requires_mockup_factory_before_code() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")
    expectations = _read(".agent-sync/skills/spec-feature/expectations.md")

    for text in (body, expectations):
        assert "Mockup Factory" in text
        assert ".mockup-validation/audit-report.md" in text
        assert ".mockup-validation/<feature_slug>/checklist.md" in text
        assert ".mockup-validation/visual-evidence/manifest.json" in text
        assert ".mockup-validation/visual-evidence/visual-report.md" in text

    assert "before Phase 1 and before any application code" in body
    assert "--require-mockup-validation" in body
    assert "status `PASS`" in body
    assert (
        "`PASSED_WITH_WARNINGS`, `ESCALATED`, `BLOCKED`, or `BLOCKED_VISUAL_NOT_RUN` blocks"
    ) in body


def test_spec_test_requires_global_design_registry_for_penflow_visual_runs() -> None:
    body = _read(".agent-sync/skills/spec-test/certification.md")
    expectations = _read(".agent-sync/skills/spec-test/expectations.md")

    for text in (body, expectations):
        assert "Global LiveSpec Design Registry" in text
        assert ".specs/design/ui.pen" not in text
        assert ".specs/features/<feature_slug>/design/ui.pen" not in text
        assert "ui.enriched.pen" not in text
        assert ".specs/design/screens/<feature_slug>/" in text
        assert ".specs/design/baselines/<feature_slug>/" in text
        assert ".specs/design/screens/index.md" in text
        assert ".specs/design/changelog.md" in text

    assert "Penflow-backed UI features must never auto-approve when mockups are missing" in body
    assert "Visual Gate Verdict: BLOCKED" in body
    assert (
        "Sync every approved runtime screenshot to `.specs/design/baselines/<feature_slug>/`"
        in body
    )


def test_spec_test_requires_mockup_factory_proof_for_penflow_visual_runs() -> None:
    body = _read(".agent-sync/skills/spec-test/certification.md")
    expectations = _read(".agent-sync/skills/spec-test/expectations.md")

    for text in (body, expectations):
        assert ".mockup-validation/audit-report.md" in text
        assert ".mockup-validation/<feature_slug>/checklist.md" in text
        assert ".mockup-validation/visual-evidence/manifest.json" in text
        assert ".mockup-validation/visual-evidence/visual-report.md" in text

    assert "Require Mockup Factory proof" in body
    assert "--require-mockup-validation" in body
    assert "status must be `PASS`" in body


def test_spec_feature_requires_binding_safe_penflow_screen_ids() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "binding-safe snake_case screen IDs" in body
    assert "Do not use kebab-case screen IDs" in body
    assert "`bookings_dashboard.appointment_card`" in body
    assert "`bookings-dashboard.appointment_card`" in body
    assert "Visible data bullets must start with a letter or underscore" in body
    assert "`Three-column appointment card grid`" in body
    assert "`3-column appointment card grid`" in body
    assert "binding_format" in body


def test_spec_feature_requires_desktop_viewport_and_non_visual_modal_transitions() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "`platform: web-desktop`" in body
    assert '`viewport: "1440x900"`' in body
    assert "Escape/backdrop must be flow transitions only" in body
    assert "Do not add `Escape key`, `Backdrop click`, or `Click backdrop`" in body
    assert "visible action rows" in body


def test_spec_feature_blocks_instead_of_manual_penflow_fallback() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "/Users/julienm/projects/penflow/.venv/bin/penflow" in body
    assert "penflow_cli_missing" in body
    assert "Never manually fabricate `ui.pen`" in body


def test_spec_feature_auto_mode_does_not_commit_without_explicit_authorization() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")
    expectations = _read(".agent-sync/skills/spec-feature/expectations.md")

    assert (
        "No commits are made by `/spec-feature` unless the user explicitly asks for a commit"
        in body
    )
    assert "Auto mode prepares commit context only" in body
    assert "Auto-commit" not in expectations
    assert "commits automatically" not in body
    assert "Auto-commit sequence" not in body
    assert "Branch proposal" not in body
    assert "git checkout -b" not in body
    assert "commit expectations" in expectations
    assert "none unless explicitly authorized" in expectations
    assert "/audit --fix" not in body
    assert "independent read-only native agent" in body
    assert "reasoning effort `high`" in body
    assert all(term not in body for term in ("Run `$audit`", "or `/audit`"))
    assert "authorized implementing agent applies necessary corrections" in body
    assert "reruns affected checks" in body
    assert "Record Done only for phases actually executed with successful evidence" in body
    assert "Preserve Pending, Skipped and BLOCKED states" in body
    assert "mandatory phase without successful proof still blocks closure" in body


def test_spec_feature_recovers_when_phase_agent_writes_artifact_without_result() -> None:
    body = _read(".agent-sync/skills/spec-feature/certification.md")

    assert "Phase Agent Timeout and Artifact Recovery" in body
    assert "plan.md exists but no PHASE_RESULT" in body
    assert (
        "livespec pipeline update --feature NNN-feature-name --phase plan --status done --timestamp"
        in body
    )
    assert "continue to Phase 2.5" in body
    assert "progress.md" in body and "implementation.md" in body
    assert "BLOCKED - phase_agent_timeout" in body


def test_ui_commands_reference_penflow_contract_artifacts() -> None:
    specify = _read(".agent-sync/skills/spec-specify/certification.md")
    plan = _read(".agent-sync/skills/spec-plan/certification.md")
    implement = _read(".agent-sync/skills/spec-implement/certification.md")
    test = _read(".agent-sync/skills/spec-test/certification.md")
    check = _read(".agent-sync/skills/spec-check/certification.md")

    assert "penflow/semantic-ui-tree.json" in specify
    assert "flow_id" in specify and "screen_id" in specify
    assert "penflow/code-ir.json" in plan
    assert "penflow/expected-ui-tree.json" in implement
    assert "Penflow Contract Gate" in test
    assert "--required-profile implementation --build-manifest" in test
    assert "extra.runner_build_manifest" in test
    assert "extra.penflow_validation_path" in test
    assert "penflow compare-tree" in test
    assert "Penflow Contract Status" in check
    assert "never read `.brainstorm/`" in check


def test_command_expectations_include_penflow_verdicts() -> None:
    for skill in ("spec-init", "spec-specify", "spec-plan"):
        body = _read(f".agent-sync/skills/{skill}/expectations.md")
        assert "Penflow Contract Verdict: ABSENT | READY | FAIL | BLOCKED" in body
        assert "certified: false" in body

    for skill in ("spec-implement", "spec-test", "spec-check"):
        body = _read(f".agent-sync/skills/{skill}/expectations.md")
        assert "Penflow Contract Verdict: ABSENT | READY | PASS | FAIL | BLOCKED" in body
        assert "certified: true" in body


def test_plan_binds_review_before_design_certification() -> None:
    body = _read(".agent-sync/skills/spec-plan/certification.md")
    gate = body[body.index("### Bound Penflow source review") : body.index("### Step 9.7")]
    assert gate.index("review-snapshot") < gate.index("--review-result")
    assert gate.index("--review-result") < gate.index("--profile design")
    assert "prior receipt and precise delta" in gate


def test_spec_feature_traceback_rule_distinguishes_diagnostics_from_failure() -> None:
    import json

    from validator.expectations import parse_expectations
    from validator.verify_output import evaluate_rules

    parsed = parse_expectations(ROOT / ".agent-sync/skills/spec-feature/expectations.md")
    rule = next(item for item in parsed.verify.must_not if item.kind == "contains")
    needle = "Traceback (most recent call last):\n"
    assert rule.payload == needle
    expectations = _read(".agent-sync/skills/spec-feature/expectations.md")
    assert '- "Traceback"' not in expectations
    assert "followed by an actual newline" in expectations
    assert "For VISUAL features" in expectations
    assert "Non-UI features do not require visual evidence" in expectations
    rules = {"must_not": [{"verb": rule.verb, "kind": rule.kind, "payload": rule.payload}]}
    detail = f"substring {needle!r}"
    diagnostic_json = json.dumps({"status": "PASS", "detail": detail, "legacy": "Traceback"})
    cases = [
        (diagnostic_json, "PASS"),
        (f"PASS: {detail}; previous rule 'Traceback'", "PASS"),
        (needle + '  File "runner.py", line 1\nValueError: broken\n', "FAIL"),
    ]
    for transcript, expected in cases:
        report = evaluate_rules(
            rules,
            artifact={"exit_code": 0, "stdout": transcript, "stderr": ""},
            active_flags=[],
            feature=None,
            project_root=ROOT,
        )
        assert report.rules[0].status == expected, transcript
    historical = evaluate_rules(
        {"must_not": [{"verb": "must_not", "kind": "contains", "payload": "Traceback"}]},
        artifact={"exit_code": 0, "stdout": diagnostic_json},
        active_flags=[],
        feature=None,
        project_root=ROOT,
    )
    assert historical.outcome == "drift"
