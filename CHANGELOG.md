<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to `pain001-fast` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.0.98] - 2026-12-11

### Changed

- Release 0.0.98 in lockstep with the pain001 suite. Validation behaviour and every error message are unchanged; no runtime dependency changes.
- Upgrade `README.md` to project-specific `cloudcdn.pro/pain001-fast` logo and `demo-0.0.98.gif` assets, live manual badge and documentation table (`https://sebastienrousseau.com/pain001-fast/`), dual-toolchain badge (`Python 3.11+ | Rust 1.89+`), full 14-repository ecosystem matrix and author copyright link.

## [0.0.97] - 2026-12-11

### Added

- Tier L3 portfolio compliance declaration (`.compliance.yml`), rendered HTML manual and `rustdoc` API reference (`scripts/build_docs.py --strict`) deployed via GitHub Pages workflow (`.github/workflows/docs.yml`), link checking (`scripts/check_links.py`), architecture decision record (`docs/adr/0001-pyo3-abi3-and-python-fallback.md`), migration guide (`docs/MIGRATION.md`) and packager guide (`docs/packaging.md`).
- `GNUmakefile` `PREFIX`/`DESTDIR` staged install contract, `pkg/` packaging recipes, CycloneDX 1.5 SBOM generator (`scripts/generate_sbom.py`), reproducible build check (`scripts/check_reproducible.py`), per-function complexity gate (`scripts/check_complexity.py` and `complexity-baseline.json`), Cargo feature powerset check (`make powerset`), `cargo-semver-checks` and Python AST API breakage gate (`scripts/check_api.py` and `api-baseline.json`), dependency baseline ratchet (`scripts/check_dependencies.py`, `dependency-baseline.json` and `docs/DEPENDENCIES.md`), ClusterFuzzLite integration (`.clusterfuzzlite/` and `.github/workflows/cflite-pr.yml`) and digest-pinned `.devcontainer/Dockerfile` CI smoke build.

### Changed

- Release 0.0.97 in lockstep with the pain001 suite. Validation behaviour and every error message are unchanged; no runtime dependency changes.
- README demo GIF loads from `cloudcdn.pro`, with a minimum-toolchain policy table, `musl` and Repology notes, and a link to the family implementation plan.

## [0.0.96] - 2026-12-08

### Changed

- Release 0.0.96 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged; no runtime
  dependency changes.
- Suite Consistency pins the core's ecosystem check at `54a865e`, the
  pain001 0.0.96 release commit (was `0926936`, 0.0.95), identical to
  the output of pain001's `scripts/render_ecosystem_workflows.py`.
- The docs-lint workflow takes actions/setup-node 7.2.0 (Dependabot
  #26).

### Security

- serde_json 1.0.151 to 1.0.157 in Cargo.lock, fixing
  RUSTSEC-2026-0649 and RUSTSEC-2026-0650. It reaches the crate only
  through criterion, a dev-dependency, so the built extension never
  contained it; `Cargo.toml` now requires `serde_json >= 1.0.157` so
  no affected release can resolve.

## [0.0.95] - 2026-12-06

### Changed

- Release 0.0.95 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged; no dependency
  version changes.
- Suite Consistency pins the core's ecosystem check at `0926936`, the
  pain001 0.0.95 release commit (was `ab0d84c`, 0.0.94), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.94] - 2026-12-05

### Changed

- Release 0.0.94 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged; no dependency
  version changes.
- Suite Consistency pins the core's ecosystem check at `ab0d84c`, the
  pain001 0.0.94 release commit (was `8d2058a`, 0.0.93), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.93] - 2026-12-04

### Changed

- Release 0.0.93 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged.
- CITATION.cff and the authors field in Cargo.toml and pyproject.toml
  name the maintainer's GitHub noreply address in place of the
  personal one, as the core already does. KEYS.asc is unchanged, so
  existing signed tags still verify.
- Suite Consistency pins the core's ecosystem check at `8d2058a`, the
  pain001 0.0.93 release commit (was `d1fa880`, 0.0.92), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.92] - 2026-12-03

### Changed

- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo), which signs
  this release's commits and tag, so `git verify-tag` against
  `KEYS.asc` succeeds for them.
- Release 0.0.92 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged.
- Suite Consistency pins the core's ecosystem check at `d1fa880`, the
  pain001 0.0.92 release commit (was `83de54e`, 0.0.91), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`. The check
  now retries a registry rate limit or timeout instead of failing.
- CI: github/codeql-action/upload-sarif 4.39.5 in the Scorecard
  workflow, in place of Dependabot #20. The action stays pinned by
  commit SHA.
- Cargo.lock moves pin-project-lite from 0.2.17, since yanked, to
  0.2.19, so `cargo audit --deny warnings` passes again. It reaches
  the tree only through criterion, a dev-dependency.

## [0.0.91] - 2026-11-25

### Changed

- Release 0.0.91 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged.
- CI: OpenSSF Scorecard action 2.6.0 (Dependabot #17), and the
  Suite Consistency workflow pins the core's ecosystem check at
  `83de54e`, the pain001 0.0.91 release commit, regenerated from
  pain001's `scripts/render_ecosystem_workflows.py`. No Rust or
  Python dependency changes.

## [0.0.90] - 2026-11-16

### Changed

- Release 0.0.90 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged.

## [0.0.89] - 2026-11-16

### Changed

- Release 0.0.89 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged.

## [0.0.88] - 2026-11-14

### Changed

- Release 0.0.88 in lockstep with the pain001 suite. Validation
  behaviour and every error message are unchanged.
- Suite Consistency pins the core's ecosystem check at `404ebb9`, the
  pain001 0.0.88 release commit. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.

## [0.0.87] - 2026-11-12

### Changed

- Release 0.0.87 in lockstep with the pain001 suite.
- Suite Consistency no longer runs on another workflow's completion
  (`workflow_run`). It audits the family daily and on dispatch, as the
  core's does, since that trigger runs with the default branch's trust
  whatever started it. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.

### Added

- The README's Security section names the project's
  [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/16561),
  meeting the OpenSSF Best Practices silver criterion
  `documentation_achievements`.

### Fixed

- Suite Consistency pins the core's ecosystem check at `febcd0a`, which
  accepts the five pain001 SDK repositories as known members not yet
  released. From the 0.0.86 release until this change every scheduled
  run failed on them as undeclared repositories.
- The devcontainer installs uv from `requirements/devcontainer.txt` with
  `--require-hashes`, so its first download is pinned by hash as well as
  by version (OpenSSF Scorecard Pinned-Dependencies).

## [0.0.86] - 2026-11-11

### Added

- Add issue forms, a pull request template, CITATION.cff and a
  markdownlint CI job (`docs-lint.yml`, configured in
  `.markdownlint-cli2.jsonc`); fix the Markdown it flagged.
- Rust unit tests for every binding, the module definition and the
  batch validator (through an embedded interpreter), with every error
  message compared in full; the pure-Python fallback now counts
  towards the 100% Python coverage floor instead of being excluded.
- Rust line and function coverage is gated at 100% by
  `make coverage-rust` (cargo-llvm-cov), part of `make check`, and by a
  `Rust coverage` job in `ci.yml`.
- `examples/`: three numbered, self-checking scripts (identifiers,
  restricted character set, batch), run by `tests/test_examples.py`.
- `tests/test_readme.py` holds the README to the canonical section
  order, refuses unresolved `{{TOKEN}}` placeholders and links to
  missing files, and runs the Python Quick Start.
- `.editorconfig`; `.pre-commit-config.yaml` with pre-commit-hooks,
  ruff (the uv.lock release), codespell and `cargo fmt`, pinned by
  commit SHA.
- `.devcontainer/` on the Rust image with Python and Node, whose
  post-create script installs uv, cargo-llvm-cov and the locked dev
  environment and ends with `make check`.
- A codespell job in `docs-lint.yml` (hash-pinned
  `requirements/docs-lint.txt`, configured in `pyproject.toml`) and
  `make docs-lint` running it with markdownlint.
- A cargo-fuzz harness (`fuzz/`, target `validators`) that checks each
  entry point's contract on arbitrary text; `make fuzz` runs it for
  `FUZZ_SECONDS`, `fuzz.yml` for two minutes on pull requests and
  weekly, and `cargo test` replays the committed seed corpus on stable.
- API documentation gate: `#![warn(missing_docs)]` (an error under
  clippy's `-D warnings`), `make doc` building rustdoc with warnings
  denied in `make check` and CI, and `tests/test_api_docs.py`
  requiring a docstring on every public Python name, from the Rust doc
  comments or the fallback.
- `GOVERNANCE.md`, `SUPPORT.md`, `MAINTAINERS.md` and
  `docs/ARCHITECTURE.md`, adapted from the core and its siblings;
  `DEVELOPMENT.md` rewritten as the single developer entry point
  (toolchain, every CI gate and its local command, coverage and
  complexity rationale, test layout, fuzzing, release model);
  `CONTRIBUTING.md` refreshed to match.
- `tests/test_docs_links.py`: every repository-relative link in the
  Markdown sources resolves.
- `LICENSE`, the dual-licence pointer the README's licence badge links
  to; the link was broken.

### Changed

- Release 0.0.86 in lockstep with the pain001 suite.
- `src/lib.rs` is split into `iban`, `bic`, `charset` and `batch`
  modules, and every function is held to the portfolio's complexity
  ceilings: clippy's `cognitive_complexity` (15) and `too_many_lines`
  (60) lints are switched on in `Cargo.toml` with thresholds in
  `clippy.toml`, and ruff's C901 (cyclomatic 10) in `pyproject.toml`.
  Behaviour and every error message are unchanged.
- The IBAN length and BIC country tables are sorted arrays searched by
  binary search, each checked by a test that builds a valid code for
  every entry.
- The extension module is declared with PyO3's declarative module
  syntax.
- `rustfmt.toml` pins rustfmt to its defaults, so a contributor's global
  configuration cannot make `cargo fmt` disagree with CI.

- The Python sources are formatted with `ruff format`, checked by
  `make lint` and the CI `ruff` step.

- `SECURITY.md` listed 0.0.2 as the supported release. It now follows
  the suite: 0.0.86 current and 0.0.85 prior receive fixes, reports go
  to GitHub Private Vulnerability Reporting or `security@pain001.com`,
  and the posture section states what the extension does and does not
  do.

- The README follows the canonical template (badge heights, the
  template's build badge, a demo GIF rendered by `make demo` from
  `.github/demo.tape`), and its claims now match the repository: musl
  is not in the release matrix and is dropped from the platforms; the
  per-call and throughput figures in the README, `docs/BENCHMARKS.md`
  and `docs/COMPARISON.md` had no benchmark in the repository behind
  them and are withdrawn; "zero allocation" now applies only to a valid
  IBAN or BIC; capabilities are "shipped, API experimental" rather than
  "production ready", matching the stability section. The package
  description, `CITATION.cff` and the module docstring no longer
  mention serialization, which the extension does not do.
- `scripts/check_release.py` also checks that the README's install
  snippet and release link name the current tag.

### Fixed

- The pure-Python fallback, used when the compiled extension cannot be
  imported, now refuses IBANs and BICs with non-ASCII characters as
  the extension does. It raised `ValueError` on a superscript digit,
  accepted accented letters, and uppercased the ligature `ﬀ` into a
  valid BIC.

## [0.0.85] - 2026-11-10

### Changed

- Coordinate the native wheel and source release with pain001 0.0.85; native validation behavior is unchanged.

## [0.0.84] - 2026-11-09

### Added

- Audit all nine suite repositories and their publication channels daily and after publishing workflows, using the shared checker pinned to a core commit.

### Fixed

- Describe the core's automatic native validation helpers accurately and link to the current source and wheel release.
- `make test` passes `PYO3_PYTHON` with the rpath, so the Rust tests
  link the same libpython the rpath names; with a venv on a different
  Python first on `PATH` they aborted with "Library not loaded".

### Changed

- Release 0.0.84 with the suite. Native validation and the Python API retain their existing behavior.

## [0.0.83] - 2026-11-09

### Changed

- Release 0.0.83 in lockstep with pain001 0.0.83. Nothing in the
  extension changed beyond the version: the validation algorithms and
  the Python API are the same as in 0.0.82, and the extension does not
  depend on the core.

## [0.0.82] - 2026-11-09

### Changed

- Join the pain001 suite at 0.0.82 by explicit maintainer decision. Preserve
  the 0.0.1 and 0.0.2 tags; subsequent releases advance one step together.
- Build CPython stable-ABI wheels for Python 3.11 and newer, and test the
  native extension on Python 3.11 through 3.14.
- Document GitHub as the distribution channel and explicit imports as the
  integration model; no PyPI publication or automatic core activation is claimed.

### Added

- A tag-driven release workflow with platform wheels, a source distribution,
  build provenance, complete asset checksums and generated release notes.
- A release-version gate across Rust, Python, lockfiles and documentation,
  plus a single `make check` gate and `make sec` dependency audit.

## [0.0.2] - 2026-10-27

### Changed

- **Breaking: the MSRV is now declared as Rust 1.89**, as `rust-version` in
  `Cargo.toml`, one floor shared with the maintainer's other Rust
  crates. The README and DEVELOPMENT.md said "Rust 1.70+", which
  nothing checked; they now name 1.89.
- **Breaking: Python 3.11 is now the minimum.** `requires-python` is
  `>=3.11,<4`, the 3.10 classifier and CI job are gone, and ruff and
  mypy target 3.11. Python 3.10 reaches end of life in October 2026,
  and the pain001 family drops it together.
- Dependencies: `pyo3` 0.29.2 to 0.30.1, `unicode-normalization`
  0.1.25 to 0.1.26, and the dev-only `criterion` 0.5.1 to 0.8.2. CI
  moves to `actions/setup-python` 7.1.0 and `Swatinem/rust-cache`
  2.9.3.

### Added

- CI on every pull request and push to `main`: rustfmt, clippy with
  warnings denied and the Rust tests on Rust 1.89 and stable, then ruff,
  mypy and pytest (100% line and branch coverage) against the built
  extension on Python 3.11 to 3.13. A DCO check and Dependabot for
  cargo and GitHub Actions come with it.

### Fixed

- `make test` linked the Rust tests against one machine's Python
  install path; it now uses the library directory of the active
  `python3`.

## [0.0.1] - 2026-09-27

### Added

- Initial release of `pain001-fast` high-throughput native acceleration core.
- Zero-allocation ISO 7064 mod-97 IBAN validator with country length checks.
- Structural ISO 9362 BIC validator with ISO 3166-1 country code verification.
- ISO 20022 restricted Latin (SWIFT-X) character set validator and NFKD transliteration.
- Parallel multi-core batch validation engine using Rayon for duplicate detection and control sums.
- PyO3 native extension bindings with complete `.pyi` type stubs.
