# Feature122: historical certification assertions target the preserved diagnostic sources.
# LiveSpec traceability anchors
# @spec(AC-001)
# @spec(AC-002)
# @spec(AC-003)
# @spec(AC-009)
# @spec(AC-010)

"""Command-contract tests for the Design Alignment Gate."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from validator.cli import app
from validator.expectations import parse_expectations

ROOT = Path(__file__).resolve().parents[1]


def _read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def test_global_workflow_documents_normalized_inputs_and_comparison_results() -> None:
    workflow = _read("system/testing/design-alignment.md")
    quality = _read("system/testing/design-alignment-quality.md")
    schema = _read("system/schemas/design-alignment-manifest.md")

    assert "livespec design-alignment compare" in workflow
    assert "Normalized JSON inputs" in workflow
    for verdict, code in (("PASS", 0), ("FAIL", 1), ("BLOCKED", 2)):
        assert any(
            row.startswith(f"| `{verdict}`") and row.endswith(f"| {code} |")
            for row in workflow.splitlines()
        )
    assert "same frame size" in quality
    assert "safe-area" in quality
    assert "design_hash" in schema
    assert "runtime_hash" in schema


def test_spec_test_documents_design_alignment_before_baseline_capture() -> None:
    body = _read(".agent-sync/skills/spec-test/certification.md")

    assert "### 4.5.0 — Design Alignment Gate" in body
    assert "system/testing/design-alignment.md" in body
    assert "Design Alignment Verdict: PASS | FAIL | BLOCKED" in body
    assert "FAIL` or `BLOCKED` prevents baseline capture" in body


def test_test_expectations_require_design_alignment_for_visual_runs() -> None:
    parsed = parse_expectations(ROOT / ".agent-sync/skills/spec-test/expectations.md")
    visual = [branch for branch in parsed.verify.when if branch.flag == "--visual"]

    # The verdict only appears when ui.pen exists, so the machine rule is a --visual "may".
    assert len(visual) == 1
    assert ("contains", "Design Alignment Verdict") in [
        (rule.kind, rule.payload) for rule in visual[0].may
    ]
    filesystem = parsed.prose_sections["4. Filesystem Effects"]
    assert ".specs/features/<feature>/design-alignment/" in filesystem


@pytest.mark.parametrize(
    ("changed_field", "expected_code", "expected_verdict"),
    [
        ("none", 0, "PASS"),
        ("text", 1, "FAIL"),
        ("bounds", 1, "FAIL"),
        ("styles", 1, "FAIL"),
        ("width", 2, "BLOCKED"),
        ("height", 2, "BLOCKED"),
        ("dpr", 2, "BLOCKED"),
        ("orientation", 2, "BLOCKED"),
        ("shape", 2, "BLOCKED"),
        ("safe_area_top", 2, "BLOCKED"),
        ("header_height", 2, "BLOCKED"),
        ("decorative_shell", 2, "BLOCKED"),
        ("invalid", 2, "BLOCKED"),
    ],
)
def test_compare_cli_accepts_normalized_json(
    tmp_path: Path, changed_field: str, expected_code: int, expected_verdict: str
) -> None:
    design = tmp_path / "design.json"
    runtime = tmp_path / "runtime.json"
    support = {
        "width": 1280,
        "height": 800,
        "dpr": 1,
        "orientation": "landscape",
        "shape": "rectangle",
        "safe_area_top": 0,
        "header_height": 52,
        "decorative_shell": False,
    }
    node = {"id": "submit", "text": "Pay", "styles": {"font_size": 14}, "bounds": {"x": 20}}
    spec = {"id": "checkout", "support": support, "nodes": [node]}
    design.write_text(json.dumps({"screens": [spec]}), encoding="utf-8")
    runtime_data: object = spec
    if changed_field == "invalid":
        runtime_data = [spec]
    elif changed_field in support:
        runtime_data = {
            **spec,
            "support": {key: value for key, value in support.items() if key != changed_field},
        }
    elif changed_field in node:
        runtime_data = {
            **spec,
            "nodes": [{key: value for key, value in node.items() if key != changed_field}],
        }
    runtime.write_text(json.dumps(runtime_data), encoding="utf-8")
    result = CliRunner().invoke(
        app,
        [
            "design-alignment",
            "compare",
            "--design",
            str(design),
            "--runtime",
            str(runtime),
            "--screen",
            "checkout",
            "--output-dir",
            str(tmp_path / "report"),
            "--json",
        ],
        catch_exceptions=False,
    )
    assert result.exit_code == expected_code, result.output
    assert json.loads(result.stdout)["verdict"] == expected_verdict
    assert (tmp_path / "report/design-alignment.manifest.json").is_file()
