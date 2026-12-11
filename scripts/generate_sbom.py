#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Generate a deterministic CycloneDX 1.5 JSON SBOM from Cargo.lock and uv.lock."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def build_sbom(root: Path = ROOT) -> dict[str, object]:
    """Construct a CycloneDX 1.5 BOM dictionary from Cargo.lock and uv.lock."""
    cargo_toml = tomllib.loads(
        (root / "Cargo.toml").read_text(encoding="utf-8")
    )["package"]
    version = cargo_toml["version"]
    cargo_lock = tomllib.loads(
        (root / "Cargo.lock").read_text(encoding="utf-8")
    )
    uv_lock = tomllib.loads((root / "uv.lock").read_text(encoding="utf-8"))
    components = [
        {
            "type": "library",
            "name": pkg["name"],
            "version": pkg["version"],
            "purl": f"pkg:cargo/{pkg['name']}@{pkg['version']}",
        }
        for pkg in cargo_lock.get("package", [])
        if "source" in pkg
    ]
    components.extend(
        {
            "type": "library",
            "name": pkg["name"],
            "version": pkg["version"],
            "purl": f"pkg:pypi/{pkg['name']}@{pkg['version']}",
        }
        for pkg in uv_lock.get("package", [])
        if pkg["name"] != "pain001-fast"
    )
    components.sort(key=lambda c: str(c["purl"]))
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "version": 1,
        "metadata": {
            "component": {
                "type": "library",
                "name": "pain001-fast",
                "version": version,
                "licenses": [{"expression": "Apache-2.0 OR MIT"}],
            }
        },
        "components": components,
    }


def main() -> int:
    """Write dist/pain001-fast.cdx.json."""
    DIST.mkdir(parents=True, exist_ok=True)
    out = DIST / "pain001-fast.cdx.json"
    out.write_text(
        json.dumps(build_sbom(ROOT), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote CycloneDX SBOM to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
