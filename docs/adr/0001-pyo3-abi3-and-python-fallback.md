<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# ADR 0001: PyO3 `abi3-py311` Extension with Verdict-Identical Python Fallback

* **Status**: Accepted
* **Date**: 2026-12-11
* **Deciders**: Sebastien Rousseau

## Context

`pain001` validates hundreds of thousands of IBANs, BICs and restricted-Latin
text fields in high-volume payment batches. Moving hot-path identifier and
batch validation to Rust reduces allocation overhead and unlocks Rayon data
parallelism, but downstream users also run on platforms without pre-built
native wheels or Rust toolchains.

## Decision

1. **CPython Stable ABI (`abi3-py311`)**: `pyproject.toml` builds `_pain001_fast`
   with `pyo3/extension-module` and `pyo3/abi3-py311`, allowing a single wheel
   per OS/architecture to load on Python 3.11, 3.12, 3.13, 3.14 and newer
   without recompiling per minor Python release.
2. **Bounded stack buffers and zero crate `unsafe`**: IBAN and BIC validation
   operate on fixed 34-byte and 11-byte stack buffers with zero crate-level
   `unsafe` blocks and `panic = "abort"` in release builds.
3. **Verdict-identical pure-Python fallback**: `python/pain001_fast/__init__.py`
   falls back to an in-package pure-Python implementation when `_pain001_fast`
   cannot be imported, and `tests/test_fallback.py` asserts identical boolean
   verdicts and detailed refusal messages across both implementations.

## Consequences

* **Positive**: One wheel per OS/arch covers all supported CPython releases,
  and environments without native wheels degrade gracefully without changing
  validation verdicts.
* **Negative**: PyO3 APIs outside the CPython Limited API cannot be used inside
  the `abi3` boundary.
