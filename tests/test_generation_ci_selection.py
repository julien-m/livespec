"""The shipped CI supplies the private AST corpus and the public pinned Penflow CLI."""

# @spec AC-006: Pinned private corpus, capability and cleanup
# ../.specs/features/079-validator-ci-prerequisites/spec.md#ac-006
# @spec AC-002: Public immutable Penflow pin without credential
# ../.specs/features/079-validator-ci-prerequisites/spec.md#ac-002

import hashlib
import os
import shlex
import subprocess
import sys
from pathlib import Path
from typing import cast

import pytest
import yaml
from pydantic import JsonValue, TypeAdapter

from tests._json_fixture import JsonFixture

REPO = Path(__file__).resolve().parents[1]
CORPUS_PATH = ".ci-deps/ai-ressources"
CORPUS_FILES = (
    "general.md",
    "python.md",
    "javascript.md",
    "cli.md",
    "stack-commands.md",
    "rust.md",
    "swift-kotlin.md",
)
WORKFLOW = REPO / ".github/workflows/ci.yml"
PENFLOW_PATH = ".ci-deps/penflow"
# Commit-map equivalent of retired private revision dcbfea6 after the public republication.
PENFLOW_COMMIT = "dd356b95f8543d025b85632ce3998eed88fef07c"
PENFLOW_JOBS = ("penflow-compatibility",)
CORE_JOBS = ("unit-tests", "integration-3a")
# First ai-ressources revision whose documents match the shipped AST catalog source hashes.
CORPUS_COMMIT = "d618c176e94ee75cf3c006adade6e52d54441aee"
CATALOG_DIR = REPO / "validator/conventions_ast/rule_catalog"
# ubuntu-latest moved to 26.04, where the pinned Playwright cannot install Chromium.
RUNNER_IMAGE = "ubuntu-24.04"


def _job(name: str) -> JsonFixture:
    """Validate the workflow mapping before inspecting heterogeneous step fixtures."""
    raw = yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)
    # Actions mappings vary by step; validate the JSON schema before fixture assertions.
    workflow = cast(JsonFixture, TypeAdapter(dict[str, JsonValue]).validate_python(raw))
    return cast(JsonFixture, workflow["jobs"][name])


def _unit_job() -> JsonFixture:
    """Return the unit-test job that consumes the private corpus."""
    return _job("unit-tests")


def _named_step(name: str) -> JsonFixture:
    """Resolve the actual shipped step, failing when absent or duplicated."""
    matches = [step for step in _unit_job()["steps"] if step.get("name") == name]
    assert len(matches) == 1
    return cast(JsonFixture, matches[0])


def test_ast_corpus_checkout_pins_private_source_and_exact_sparse_files() -> None:
    step = _named_step("Checkout pinned normative corpus")
    assert step["uses"] == "actions/checkout@v4"
    assert step["with"] == {
        "repository": "julien-m/ai-ressources",
        "ref": CORPUS_COMMIT,
        "ssh-key": "${{ secrets.AIRESOURCES_READONLY_DEPLOY_KEY }}",
        "persist-credentials": "false",
        "path": CORPUS_PATH,
        "sparse-checkout": "".join(f"/code-conventions/{name}\n" for name in CORPUS_FILES),
        "sparse-checkout-cone-mode": "false",
    }
    assert _unit_job()["env"]["AIRESOURCES"] == "${{ github.workspace }}/" + CORPUS_PATH


def test_missing_private_corpus_capability_fails_before_checkout(tmp_path: Path) -> None:
    step = _named_step("Require read-only normative corpus capability")
    assert step["env"] == {"AIRESOURCES_KEY": "${{ secrets.AIRESOURCES_READONLY_DEPLOY_KEY }}"}
    # Exercise the shipped empty-key guard without network access or a credential.
    result = subprocess.run(
        ["bash", "-c", step["run"]],
        cwd=tmp_path,
        env={**os.environ, "AIRESOURCES_KEY": ""},
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr == (
        "AST tests require AIRESOURCES_READONLY_DEPLOY_KEY for the pinned private corpus.\n"
    )


def test_corpus_cleanup_runs_after_all_consumers_even_when_a_check_fails(tmp_path: Path) -> None:
    step = _named_step("Remove private normative corpus")
    assert step["if"] == "always()"
    steps = _unit_job()["steps"]
    names = [row.get("name") for row in steps]
    assert names.index("Require read-only normative corpus capability") < names.index(
        "Checkout pinned normative corpus"
    )
    consumer_indices = [
        index for index, row in enumerate(steps) if row.get("run", "").startswith("pytest ")
    ]
    assert names.index("Checkout pinned normative corpus") < min(consumer_indices)
    assert names.index("Remove private normative corpus") > max(consumer_indices)
    corpus = tmp_path / CORPUS_PATH
    corpus.mkdir(parents=True)
    (corpus / "sentinel.md").write_text("isolated test fixture")
    retained = tmp_path / "keep.txt"
    retained.write_text("unrelated")
    # CI runners expose `python`; locally only `python3` may exist, so the step gets an
    # explicit `python` shim to the running interpreter instead of the developer's PATH.
    shim_bin = tmp_path / "interpreter-shim"
    shim_bin.mkdir()
    shim = shim_bin / "python"
    shim.write_text(f'#!/bin/sh\nexec {shlex.quote(sys.executable)} "$@"\n')
    shim.chmod(0o755)
    # Exercise actual cleanup in an isolated cwd; unrelated files must survive.
    result = subprocess.run(
        ["bash", "-c", step["run"]],
        cwd=tmp_path,
        env={**os.environ, "PATH": f"{shim_bin}{os.pathsep}{os.environ.get('PATH', '')}"},
        capture_output=True,
        timeout=20,
    )
    assert result.returncode == 0, result.stderr
    assert not corpus.exists()
    assert retained.read_text() == "unrelated"


def test_private_source_is_not_uploaded_or_cached() -> None:
    steps = _unit_job()["steps"]
    uses = [step["uses"] for step in steps if "uses" in step]
    assert not any("upload-artifact" in action or "actions/cache" in action for action in uses)
    uv_steps = [step for step in steps if step.get("uses") == "astral-sh/setup-uv@v5"]
    assert len(uv_steps) == 1
    assert uv_steps[0]["with"]["enable-cache"] == "false"


@pytest.mark.parametrize(
    ("version", "expected_exit"), [("ast-grep 0.44.0", 0), ("sg from shadow", 1)]
)
def test_ast_backend_identity_guard_rejects_unix_group_command(
    tmp_path: Path, version: str, expected_exit: int
) -> None:
    install = _named_step("Install pinned AST backend")
    verify = _named_step("Verify AST backend identity")
    assert install["run"] == "npm install --global @ast-grep/cli@0.44.0"
    steps = _unit_job()["steps"]
    assert steps.index(install) < steps.index(verify)
    consumer = next(
        index for index, step in enumerate(steps) if step.get("run", "").startswith("pytest ")
    )
    assert steps.index(verify) < consumer
    binary = tmp_path / "sg"
    # Controlled versions test the shipped guard against Ubuntu's ambiguous command name.
    binary.write_text("#!/bin/sh\nprintf '%s\\n' " + shlex.quote(version) + "\n")
    binary.chmod(0o755)
    result = subprocess.run(
        ["bash", "-c", verify["run"]],
        cwd=tmp_path,
        env={**os.environ, "PATH": f"{tmp_path}:/usr/bin:/bin"},
        capture_output=True,
        timeout=20,
    )
    assert result.returncode == expected_exit


@pytest.mark.parametrize("job_name", PENFLOW_JOBS)
def test_penflow_checkout_pins_public_commit_without_credential(job_name: str) -> None:
    steps = _job(job_name)["steps"]
    checkouts = [step for step in steps if step.get("name") == "Checkout pinned Penflow CLI"]
    assert len(checkouts) == 1
    assert checkouts[0]["uses"] == "actions/checkout@v4"
    assert checkouts[0]["with"] == {
        "repository": "julien-m/penflow",
        "ref": PENFLOW_COMMIT,
        "persist-credentials": "false",
        "path": PENFLOW_PATH,
    }


def test_workflow_requests_no_penflow_credential_or_capability_gate() -> None:
    text = WORKFLOW.read_text()
    assert "PENFLOW_READONLY_DEPLOY_KEY" not in text
    assert "PENFLOW_KEY" not in text
    for job_name in PENFLOW_JOBS:
        names = [step.get("name") for step in _job(job_name)["steps"]]
        assert "Require read-only Penflow capability" not in names


@pytest.mark.parametrize("job_name", PENFLOW_JOBS)
def test_real_penflow_cli_is_installed_before_every_pytest_consumer(job_name: str) -> None:
    steps = _job(job_name)["steps"]
    names = [step.get("name") for step in steps]
    install = names.index("Install pinned Penflow CLI")
    cleanup = names.index("Remove Penflow dependency checkout")
    assert steps[install]["run"] == f"uv pip install --no-cache --system ./{PENFLOW_PATH}"
    assert names.index("Checkout pinned Penflow CLI") < install < cleanup
    assert steps[cleanup]["if"] == "always()"
    consumers = [
        i
        for i, step in enumerate(steps)
        if any(line.lstrip().startswith("pytest ") for line in step.get("run", "").splitlines())
    ]
    assert consumers
    assert cleanup < min(consumers)


@pytest.mark.parametrize("job_name", CORE_JOBS)
def test_required_jobs_run_on_a_runner_image_supported_by_playwright(job_name: str) -> None:
    assert _job(job_name)["runs-on"] == RUNNER_IMAGE


@pytest.mark.parametrize("job_name", CORE_JOBS)
def test_core_pytest_jobs_do_not_install_or_require_penflow(job_name: str) -> None:
    steps = _job(job_name)["steps"]
    assert all("penflow" not in str(step.get("with", {})).lower() for step in steps)
    run_steps = [step["run"] for step in steps if "run" in step]
    assert not any("pip install" in run and "penflow" in run for run in run_steps)
    assert any("not requires_penflow_cli" in run for run in run_steps if run.startswith("pytest "))


def test_compatibility_selects_cases_by_test_requirement() -> None:
    steps = _job("penflow-compatibility")["steps"]
    assert any(
        line.lstrip().startswith("pytest ") and "-m requires_penflow_cli" in line
        for step in steps
        for line in step.get("run", "").splitlines()
    )


def _catalog_pins() -> set[tuple[str, str]]:
    """Collect every (source document, source hash) pair declared by the shipped catalogs."""
    pins: set[tuple[str, str]] = set()
    for path in sorted(CATALOG_DIR.glob("*.yaml")):
        for rule in yaml.safe_load(path.read_text())["rules"]:
            pins.add((rule["source_path"].removeprefix("ai-ressources/"), rule["source_hash"]))
    return pins


def test_corpus_pin_matches_every_shipped_catalog_source_hash() -> None:
    """The workflow ref and the catalog hashes must change together (079 FR-005)."""
    ref = _named_step("Checkout pinned normative corpus")["with"]["ref"]
    clone = os.environ.get("AIRESOURCES", "")
    probe = ["git", "-C", clone, "cat-file", "-e", f"{ref}^{{commit}}"]
    # Read-only git query of the configured corpus clone; skip when it lacks the pinned commit.
    if not clone or subprocess.run(probe, capture_output=True, check=False).returncode:
        pytest.skip("pinned corpus commit unavailable in $AIRESOURCES")
    pins = _catalog_pins()
    assert pins
    for source, expected in sorted(pins):
        # Read-only git query: the exact blob at the pinned revision.
        blob = subprocess.run(
            ["git", "-C", clone, "show", f"{ref}:{source}"], capture_output=True, check=True
        ).stdout
        assert f"sha256:{hashlib.sha256(blob).hexdigest()}" == expected, source
