#!/usr/bin/env python3
"""Validador de integridad documental del GEO Control Plane.

Comprueba cuatro invariantes:

1. Todos los YAML del repositorio parsean.
2. Todos los ficheros canonicos existen.
3. El manifiesto declara cada fichero canonico.
4. El README registra el producto y sus rutas principales.

El modulo expone ``validate()`` para poder probarse sin subproceso; el
punto de entrada CLI mantiene el formato de salida historico.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY_ROOT = ROOT.parent

YAML_TARGETS = (
    "GEO-MANIFEST.yaml",
    "../.github/workflows/validate.yml",
)

REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "GEO-MANIFEST.yaml",
    "MASTER_INDEX.md",
    "QUICKSTART.md",
    "docs/ARCHITECTURE.md",
    "docs/WORKFLOWS.md",
    "docs/GATES.md",
    "docs/RUNTIME_LIMITS.md",
    "examples/audit-only-example.md",
    "examples/safe-code-change-example.md",
    "examples/red-review-example.md",
    "examples/diverge-example.md",
    "examples/validate-yaml-example.md",
    "scripts/validate_yaml.py",
)

REPOSITORY_FILES = (
    "../README.md",
    "../LICENSE",
    "../SECURITY.md",
    "../CONTRIBUTING.md",
    "../CODE_OF_CONDUCT.md",
    "../.gitignore",
    "../.github/workflows/validate.yml",
)

README_MARKERS = ("GEO Control Plane", "Core Routes")


def load_yaml(path: Path):
    """Carga un YAML en UTF-8."""
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def validate(root: Path = ROOT) -> list[str]:
    """Devuelve el informe de validacion; ``RESULT PASS`` si todo cuadra."""
    for relative in YAML_TARGETS:
        path = root / relative
        try:
            load_yaml(path)
        except (OSError, yaml.YAMLError) as exc:
            return [f"YAML_PARSE_FAIL {relative} {type(exc).__name__}"]

    manifest = load_yaml(root / "GEO-MANIFEST.yaml")
    if not isinstance(manifest, dict):
        return ["MANIFEST_FORMAT_FAIL no es un mapping"]

    canonical_files = manifest.get("canonical_files") or []
    repository_files = manifest.get("repository_files") or []

    missing = [name for name in REQUIRED_FILES if not (root / name).exists()]
    missing += [name for name in REPOSITORY_FILES if not (root / name).exists()]
    if missing:
        return ["FILES_MISSING " + ",".join(missing)]

    unregistered = [name for name in REQUIRED_FILES if name not in canonical_files]
    unregistered += [name for name in REPOSITORY_FILES if name not in repository_files]
    if unregistered:
        return ["MANIFEST_INDEX_FAIL " + ",".join(unregistered)]

    readme = (root / "README.md").read_text(encoding="utf-8")
    if any(marker not in readme for marker in README_MARKERS):
        return ["README_REGISTRATION_FAIL"]

    return [
        f"YAML_PARSE_PASS {len(YAML_TARGETS)}",
        "MANIFEST_INDEX_PASS",
        "README_REGISTRATION_PASS",
        f"FILES_CHECKED {len(REQUIRED_FILES) + len(REPOSITORY_FILES)}",
        "RESULT PASS",
    ]


def main(argv: list[str] | None = None) -> int:
    """Punto de entrada CLI."""
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]).resolve() if args else ROOT
    report = validate(root)
    for line in report:
        print(line)
    return 0 if report[-1] == "RESULT PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
