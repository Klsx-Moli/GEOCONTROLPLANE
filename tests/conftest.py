"""Fixtures compartidas: arbol sintetico con la misma forma que el repo real."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = REPO_ROOT / "geo-control-plane" / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import validate_yaml  # noqa: E402

VALID_README = "# GEO Control Plane\n\n## Core Routes\n\n- `/audit`\n"


@pytest.fixture()
def repo(tmp_path: Path) -> Path:
    """Construye un repositorio minimo que deberia validar en verde."""
    root = tmp_path / "geo-control-plane"
    root.mkdir()

    for name in validate_yaml.REQUIRED_FILES:
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            VALID_README if name == "README.md" else "placeholder\n", encoding="utf-8"
        )

    for name in validate_yaml.REPOSITORY_FILES:
        target = (root / name).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("placeholder\n", encoding="utf-8")

    manifest = (
        "canonical_files:\n"
        + "".join(f"  - {name}\n" for name in validate_yaml.REQUIRED_FILES)
        + "repository_files:\n"
        + "".join(f"  - {name}\n" for name in validate_yaml.REPOSITORY_FILES)
    )
    (root / "GEO-MANIFEST.yaml").write_text(manifest, encoding="utf-8")
    return root
