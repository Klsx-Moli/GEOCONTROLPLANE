"""Pruebas del validador de integridad documental."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest
import validate_yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "geo-control-plane" / "scripts" / "validate_yaml.py"


def test_real_repository_passes() -> None:
    report = validate_yaml.validate()
    assert report[-1] == "RESULT PASS"


def test_report_is_deterministic_and_complete() -> None:
    report = validate_yaml.validate()
    assert report == [
        "YAML_PARSE_PASS 2",
        "MANIFEST_INDEX_PASS",
        "README_REGISTRATION_PASS",
        "FILES_CHECKED 24",
        "RESULT PASS",
    ]


def test_fixture_passes(repo: Path) -> None:
    assert validate_yaml.validate(repo)[-1] == "RESULT PASS"


def test_missing_canonical_file_is_reported(repo: Path) -> None:
    (repo / "docs" / "GATES.md").unlink()
    report = validate_yaml.validate(repo)
    assert report[0].startswith("FILES_MISSING ")
    assert "docs/GATES.md" in report[0]


def test_missing_repository_file_is_reported(repo: Path) -> None:
    (repo.parent / "CODE_OF_CONDUCT.md").unlink()
    report = validate_yaml.validate(repo)
    assert "CODE_OF_CONDUCT.md" in report[0]


def test_unregistered_file_fails_the_manifest_index(repo: Path) -> None:
    manifest = repo / "GEO-MANIFEST.yaml"
    text = manifest.read_text(encoding="utf-8").replace("  - docs/GATES.md\n", "")
    manifest.write_text(text, encoding="utf-8")
    report = validate_yaml.validate(repo)
    assert report[0].startswith("MANIFEST_INDEX_FAIL ")
    assert "docs/GATES.md" in report[0]


def test_readme_without_markers_fails(repo: Path) -> None:
    (repo / "README.md").write_text("# Otro producto\n", encoding="utf-8")
    assert validate_yaml.validate(repo) == ["README_REGISTRATION_FAIL"]


def test_malformed_yaml_is_reported_without_traceback(repo: Path) -> None:
    (repo / "GEO-MANIFEST.yaml").write_text("clave: [sin cerrar\n", encoding="utf-8")
    report = validate_yaml.validate(repo)
    assert report[0].startswith("YAML_PARSE_FAIL ")
    assert "GEO-MANIFEST.yaml" in report[0]


def test_manifest_that_is_not_a_mapping_is_rejected(repo: Path) -> None:
    (repo / "GEO-MANIFEST.yaml").write_text("- uno\n- dos\n", encoding="utf-8")
    assert validate_yaml.validate(repo) == ["MANIFEST_FORMAT_FAIL no es un mapping"]


def test_cli_exit_code_and_output() -> None:
    completed = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert completed.returncode == 0
    assert completed.stdout.strip().splitlines()[-1] == "RESULT PASS"


def test_cli_fails_on_broken_tree(repo: Path) -> None:
    (repo / "LICENSE").unlink()
    completed = subprocess.run(
        [sys.executable, str(SCRIPT), str(repo)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert completed.returncode == 1
    assert "FILES_MISSING" in completed.stdout


@pytest.mark.parametrize("relative", ["README.md", "README.es.md"])
def test_bilingual_readmes_are_consistent(relative: str) -> None:
    from validate_yaml import ROOT

    text = (ROOT / relative).read_text(encoding="utf-8")
    assert "GEO Control Plane" in text
