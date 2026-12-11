<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Packaging Guide for Distribution Maintainers

This document provides downstream packagers with the metadata, build contract,
verification steps and policy guarantees for `pain001-fast`.

## License grant

`pain001-fast` is dual-licensed under `Apache-2.0 OR MIT`, at the recipient's
option. See [`LICENSE`](../LICENSE), [`LICENSE-APACHE`](../LICENSE-APACHE) and
[`LICENSE-MIT`](../LICENSE-MIT).

## Minimum-toolchain policy

| Toolchain | Floor | CI matrix | Policy |
| :--- | :--- | :--- | :--- |
| Rust (MSRV) | 1.89 | 1.89 and stable | Raised only by documented maintainer decision in [`docs/POLICIES.md`](POLICIES.md) |
| Python | 3.11 | 3.11 to 3.14 (Linux, macOS) | Stable ABI (`abi3-py311`) covers Python 3.11+ |
| Maturin | 1.16.0 | 1.16.0 | PEP 517 backend pinned in `pyproject.toml` |

## Native wheels, `musl` targets, CLI assets and Repology status

* **`abi3` wheels and `musl`**: `pain001-fast` builds a CPython `cdylib`
  extension (`_pain001_fast.abi3.so`) rather than a standalone executable.
  GitHub Releases ship `abi3-py311` wheels for Linux (`x86_64`, `aarch64`),
  macOS (`arm64`, `x86_64`) and Windows (`x86_64`). Alpine and `musl`-based
  distributions can build `musllinux` wheels offline via
  `maturin build --release --locked --target x86_64-unknown-linux-musl`.
* **CLI manpage and completions**: Because `pain001-fast` is an importable
  Python/Rust library with no standalone CLI binary (the only `[[bin]]` in the
  tree is the unshipped `fuzz/` harness), manpage and shell completion files
  are not installed; `GNUmakefile` stages package documentation under
  `$(DESTDIR)$(PREFIX)/share/doc/pain001-fast/`.
* **Repology tracking**: `pain001-fast` is distributed via GitHub Releases and
  is not yet tracked in two or more Linux distributions on Repology. Reference
  packaging manifests live under [`pkg/`](../pkg/) (`debian`, `rpm`, `homebrew`,
  `nix`).

## Offline and reproducible builds

Vendor Cargo crates with `cargo vendor` and build with `--frozen --offline`:

```sh
maturin build --release --locked
make reproducible
make sbom
```

## Cryptographic verification

Release tags are signed (`KEYS.asc`) and every wheel, source tarball and
CycloneDX SBOM carries SLSA build provenance attestations (`gh attestation
verify`). See [`pkg/VERIFY.md`](../pkg/VERIFY.md).
