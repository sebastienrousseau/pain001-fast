#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce per-function complexity ceilings across Rust and Python sources.

Rust sources are measured with ``rust-code-analysis-cli`` against:
    cyclomatic <= 10, cognitive <= 15, Halstead difficulty <= 30,
    lines <= 60 per function (and <= 500 per file).
Python sources are checked via ``ast`` for cyclomatic <= 10 and lines <= 60.
Existing offenders in ``complexity-baseline.json`` may only shrink.
"""

from __future__ import annotations

import argparse
import ast
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "complexity-baseline.json"
RUST_PATHS = ("src", "fuzz/fuzz_targets")
PYTHON_PATHS = ("python", "scripts", "examples")
CEILINGS = {
    "cyclomatic": 10.0,
    "cognitive": 15.0,
    "halstead": 30.0,
    "sloc": 60.0,
}
FILE_SLOC = 500.0


def _collect_rust(
    node: dict[str, Any], rel: str, out: dict[str, dict[str, float]]
) -> None:
    if node.get("kind") == "function":
        m = node["metrics"]
        metrics = {
            "cyclomatic": float(m["cyclomatic"]["sum"]),
            "cognitive": float(m["cognitive"]["sum"]),
            "halstead": round(float(m["halstead"].get("difficulty") or 0), 1),
            "sloc": float(m["loc"]["sloc"]),
        }
        key = f"{rel}::{node['name']}"
        prev = out.get(key, metrics)
        out[key] = {k: max(v, prev[k]) for k, v in metrics.items()}
    for child in node.get("spaces", []):
        _collect_rust(child, rel, out)


def measure_rust() -> tuple[dict[str, dict[str, float]], dict[str, float]]:
    """Measure Rust functions and file line counts with rust-code-analysis."""
    functions: dict[str, dict[str, float]] = {}
    files: dict[str, float] = {}
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ["rust-code-analysis-cli", "-m", "-O", "json", "-o", tmp]
        for rel in RUST_PATHS:
            cmd.extend(["-p", str(ROOT / rel)])
        subprocess.run(cmd, check=True, capture_output=True)
        for report in sorted(Path(tmp).rglob("*.json")):
            data = json.loads(report.read_text(encoding="utf-8"))
            name = Path(data["name"]).resolve().relative_to(ROOT).as_posix()
            files[name] = float(data["metrics"]["loc"]["sloc"])
            _collect_rust(data, name, functions)
    return functions, files


def _py_cyclomatic(node: ast.AST) -> int:
    branches = (
        ast.If,
        ast.For,
        ast.AsyncFor,
        ast.While,
        ast.ExceptHandler,
        ast.IfExp,
        ast.comprehension,
    )
    score = 1
    for child in ast.walk(node):
        if isinstance(child, branches):
            score += 1
        elif isinstance(child, ast.BoolOp):
            score += len(child.values) - 1
    return score


def measure_python() -> tuple[dict[str, dict[str, float]], dict[str, float]]:
    """Measure Python functions and file line counts via stdlib AST."""
    functions: dict[str, dict[str, float]] = {}
    files: dict[str, float] = {}
    for top in PYTHON_PATHS:
        for path in sorted((ROOT / top).rglob("*.py")):
            rel = path.relative_to(ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            files[rel] = float(len(text.splitlines()))
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    sloc = float(
                        (node.end_lineno or node.lineno) - node.lineno + 1
                    )
                    functions[f"{rel}::{node.name}"] = {
                        "cyclomatic": float(_py_cyclomatic(node)),
                        "cognitive": 0.0,
                        "halstead": 0.0,
                        "sloc": sloc,
                    }
    return functions, files


def _over(metrics: dict[str, float]) -> dict[str, float]:
    return {k: v for k, v in metrics.items() if v > CEILINGS[k]}


def current_offenders() -> dict[str, dict[str, float]]:
    """Return all file and function metrics currently exceeding ceilings."""
    rust_fn, rust_files = measure_rust()
    py_fn, py_files = measure_python()
    offenders: dict[str, dict[str, float]] = {}
    for rel, count in sorted({**rust_files, **py_files}.items()):
        if count > FILE_SLOC:
            offenders[rel] = {"file_sloc": count}
    for key, metrics in sorted({**rust_fn, **py_fn}.items()):
        over = _over(metrics)
        if over:
            offenders[key] = over
    return offenders


def compare(
    current: dict[str, dict[str, float]],
    baseline: dict[str, dict[str, float]],
) -> list[str]:
    """Return new regressions or stale baseline entries."""
    issues: list[str] = []
    for key, metrics in current.items():
        allowed = baseline.get(key, {})
        for metric, value in metrics.items():
            if metric not in allowed:
                issues.append(f"{key}: {metric} {value} exceeds ceiling")
            elif value > allowed[metric]:
                issues.append(
                    f"{key}: {metric} rose from {allowed[metric]} to {value}"
                )
    for key, metrics in baseline.items():
        for metric, value in metrics.items():
            now = current.get(key, {}).get(metric)
            if now is None or now < value:
                issues.append(
                    f"{key}: {metric} improved from {value}; run --update"
                )
    return issues


def main(argv: list[str] | None = None) -> int:
    """Check complexity against complexity-baseline.json or update it."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true")
    args = parser.parse_args(argv)
    current = current_offenders()
    if args.update:
        BASELINE.write_text(
            json.dumps(current, indent=2, sort_keys=True) + "\n"
        )
        print(f"Wrote complexity baseline ({len(current)} offenders)")
        return 0
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    issues = compare(current, baseline)
    for issue in issues:
        print(f"  - {issue}", file=sys.stderr)
    if issues:
        return 1
    print(f"complexity: {len(current)} baselined offenders, none worse")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
