#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check Python stub and fallback API signatures against api-baseline.json."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUB = ROOT / "python" / "pain001_fast" / "__init__.pyi"
BASELINE = ROOT / "api-baseline.json"


def _signature(func: ast.FunctionDef) -> list[str]:
    args = func.args
    pos = [a.arg for a in args.posonlyargs + args.args if a.arg != "self"]
    defaults_offset = len(pos) - len(args.defaults)
    return [
        f"{name}=" if idx >= defaults_offset else name
        for idx, name in enumerate(pos)
    ]


def extract_api(stub_path: Path = STUB) -> dict[str, list[str]]:
    """Extract public callable signatures from the package .pyi type stub."""
    tree = ast.parse(stub_path.read_text(encoding="utf-8"))
    surface: dict[str, list[str]] = {}
    for node in ast.iter_child_nodes(tree):
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            surface[f"pain001_fast.{node.name}"] = _signature(node)
    return dict(sorted(surface.items()))


def diff_api(
    baseline: dict[str, list[str]], current: dict[str, list[str]]
) -> list[str]:
    """Return breaking removals or signature mismatches."""
    issues: list[str] = []
    for symbol, old_sig in sorted(baseline.items()):
        if symbol not in current:
            issues.append(f"removed public symbol: {symbol}")
        elif current[symbol] != old_sig:
            issues.append(
                f"changed signature for {symbol}: "
                f"{old_sig} -> {current[symbol]}"
            )
    return issues


def main(argv: list[str] | None = None) -> int:
    """Update or check api-baseline.json."""
    args = sys.argv[1:] if argv is None else argv
    current = extract_api(STUB)
    if "--update" in args:
        BASELINE.write_text(json.dumps(current, indent=2) + "\n")
        print(f"Wrote API baseline ({len(current)} symbols)")
        return 0
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    issues = diff_api(baseline, current)
    for issue in issues:
        print(f"BREAKING: {issue}", file=sys.stderr)
    if issues:
        return 1
    print(f"OK: public Python API compatible ({len(current)} symbols)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
