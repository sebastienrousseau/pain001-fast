#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Hold Rust, Python, Action and image dependencies to a shrinking baseline."""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "dependency-baseline.json"

USES_RE = re.compile(r"^\s*(?:-\s*)?uses:\s*([^@\s#]+)", re.MULTILINE)
FROM_RE = re.compile(r"^\s*FROM\s+(?:--\S+\s+)*([^\s@:]+)", re.MULTILINE)
REQ_RE = re.compile(r"^([A-Za-z0-9_.-]+)==", re.MULTILINE)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def _cargo_packages(root: Path) -> set[str]:
    names: set[str] = set()
    for rel in ("Cargo.lock", "fuzz/Cargo.lock"):
        lock = tomllib.loads(_read(root / rel) or "version = 3")
        names.update(
            pkg["name"] for pkg in lock.get("package", []) if "source" in pkg
        )
    return names


def _python_packages(root: Path) -> set[str]:
    uv = tomllib.loads(_read(root / "uv.lock") or "version = 1")
    names = {
        pkg["name"].lower()
        for pkg in uv.get("package", [])
        if pkg["name"] != "pain001-fast"
    }
    for txt in sorted((root / "requirements").glob("*.txt")):
        names.update(m.lower() for m in REQ_RE.findall(_read(txt)))
    return names


def _actions(root: Path) -> set[str]:
    refs: set[str] = set()
    for wf in sorted((root / ".github").rglob("*.y*ml")):
        refs.update(
            m for m in USES_RE.findall(_read(wf)) if not m.startswith("./")
        )
    return refs


def _images(root: Path) -> set[str]:
    found: set[str] = set()
    for df in sorted(root.rglob("*Dockerfile*")):
        if ".git" not in df.parts and "target" not in df.parts:
            found.update(FROM_RE.findall(_read(df)))
    return found


def current_inventory(root: Path = ROOT) -> dict[str, list[str]]:
    """Collect sorted dependency lists across Cargo, Python, Actions, images."""
    return {
        "actions": sorted(_actions(root)),
        "cargo": sorted(_cargo_packages(root)),
        "images": sorted(_images(root)),
        "python": sorted(_python_packages(root)),
    }


def _direct_crates(root: Path) -> set[str]:
    names: set[str] = set()
    for rel in ("Cargo.toml", "fuzz/Cargo.toml"):
        manifest = tomllib.loads(_read(root / rel))
        for table_name in (
            "dependencies",
            "dev-dependencies",
            "build-dependencies",
        ):
            for key, spec in manifest.get(table_name, {}).items():
                if isinstance(spec, dict) and "path" in spec:
                    continue
                names.add(key.lower())
    return names


def undocumented_direct(root: Path = ROOT) -> list[str]:
    """Return direct Rust crates absent from docs/DEPENDENCIES.md."""
    inv = _read(root / "docs" / "DEPENDENCIES.md")
    documented = {
        m.lower()
        for m in re.findall(r"^\|\s*`([^`]+)`\s*\|", inv, re.MULTILINE)
    }
    return sorted(_direct_crates(root) - documented)


def _added_items(
    now: dict[str, list[str]], base: dict[str, list[str]]
) -> list[str]:
    found: list[str] = []
    for kind, items in now.items():
        allowed = set(base.get(kind, []))
        for item in sorted(set(items) - allowed):
            found.append(f"{kind}: {item}")
    return found


def _report_errors(prefix: str, items: list[str]) -> int:
    for item in items:
        print(f"ERROR: {prefix}: {item}", file=sys.stderr)
    return 1 if items else 0


def main(argv: list[str] | None = None) -> int:
    """Check or update dependency-baseline.json."""
    args = sys.argv[1:] if argv is None else argv
    now = current_inventory(ROOT)
    if _report_errors("undocumented direct crate", undocumented_direct(ROOT)):
        return 1
    if "--update" in args:
        BASELINE.write_text(json.dumps(now, indent=2) + "\n")
        print("Updated dependency-baseline.json")
        return 0
    added = _added_items(now, json.loads(_read(BASELINE) or "{}"))
    if _report_errors("new unbaselined dependency", added):
        return 1
    print("OK: dependencies within committed baseline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
