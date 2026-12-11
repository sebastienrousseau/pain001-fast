<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Dependency Inventory

Direct Rust crates (`Cargo.toml` and `fuzz/Cargo.toml`) and Python build/dev
packages (`pyproject.toml`) held to
[`dependency-baseline.json`](../dependency-baseline.json) (`AGENTS.md`
section 11).

## Rust dependencies

| Crate | Scope | Rationale |
| :--- | :--- | :--- |
| `pyo3` | Runtime | Audited Rust-to-CPython `abi3-py311` FFI bindings |
| `rayon` | Runtime | Work-stealing data parallelism for `validate_payment_batch` |
| `unicode-normalization` | Runtime | Unicode NFKD decomposition for restricted-Latin transliteration |
| `criterion` | Dev | Microbenchmark harness |
| `serde_json` | Dev | Explicit floor pinning transitive `criterion` crate past RUSTSEC-2026-0649/0650 |
| `libfuzzer-sys` | Fuzz (`fuzz/`) | Approved libFuzzer binding for `cargo-fuzz` and ClusterFuzzLite |

## Python build and development dependencies

| Package | Scope | Rationale |
| :--- | :--- | :--- |
| `maturin` | Build / Dev | PEP 517 build backend compiling PyO3 `abi3` wheels |
| `pytest` | Dev | Python integration and parity test runner |
| `pytest-cov` | Dev | 100% line and branch coverage enforcement on Python layer |
| `pytest-benchmark` | Dev | Python-level validation benchmark fixture support |
| `ruff` | Dev | Python linter, formatter and McCabe complexity gate |
| `mypy` | Dev | Strict static type checker on `python/pain001_fast` |
