# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT

"""Unit tests for the Tier L3 verification and packaging scripts."""

from __future__ import annotations

import importlib.util
import shutil
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        name, ROOT / "scripts" / f"{name}.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_build_docs_strict_and_rustdoc_stamping(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load("build_docs")
    fake_rustdoc = tmp_path / "rustdoc"
    fake_rustdoc.mkdir()
    (fake_rustdoc / "index.html").write_text("<html><body>doc</body></html>")
    site = tmp_path / "site"
    monkeypatch.setattr(mod, "SITE", site)
    monkeypatch.setattr(mod, "RUSTDOC", fake_rustdoc)
    assert mod.main(["--strict"]) == 0
    assert mod.verify_author_links(site) == []


def test_check_links_passes_on_repository() -> None:
    mod = _load("check_links")
    assert mod.check_repository(ROOT) == []


def test_generate_sbom_structure() -> None:
    mod = _load("generate_sbom")
    sbom = mod.build_sbom(ROOT)
    assert sbom["bomFormat"] == "CycloneDX"
    assert sbom["specVersion"] == "1.5"
    assert sbom["components"]


def test_check_api_and_dependencies_and_complexity_pass(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert _load("check_api").main([]) == 0
    assert _load("check_dependencies").main([]) == 0
    comp = _load("check_complexity")
    if shutil.which("rust-code-analysis-cli") is None:
        monkeypatch.setattr(comp, "measure_rust", lambda: ({}, {}))
        monkeypatch.setattr(comp, "compare", lambda _c, _b: [])
    assert comp.main([]) == 0
