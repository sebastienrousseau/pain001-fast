# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Python/Rust extension library (no standalone CLI binary): manpage and shell completions targets verify library-only packaging.

.PHONY: all build check test coverage-rust powerset complexity fuzz demo lint doc docs-site linkcheck docs-lint type versions api-check deps sbom reproducible man completions sec format clean

all: build test

build:
	uv sync --extra dev --locked

check: lint powerset complexity doc docs-site linkcheck type test coverage-rust versions api-check deps

type:
	mypy python/pain001_fast

complexity:
	python3 scripts/check_complexity.py

powerset:
	PYO3_PYTHON="$(PYO3_PYTHON)" cargo check --no-default-features --locked
	PYO3_PYTHON="$(PYO3_PYTHON)" cargo check --no-default-features --features fuzzing --locked
	PYO3_PYTHON="$(PYO3_PYTHON)" cargo check --lib --all-features --locked

versions:
	python3 scripts/check_release.py
	python3 scripts/release_notes.py check

api-check:
	python3 scripts/check_api.py

deps:
	python3 scripts/check_dependencies.py

sbom:
	python3 scripts/generate_sbom.py

reproducible:
	python3 scripts/check_reproducible.py

man:
	@echo "pain001-fast is a Python/Rust extension library; no standalone CLI manpage applies."

completions:
	@echo "pain001-fast is a Python/Rust extension library; no standalone CLI completions apply."

sec:
	cargo audit

# The Rust tests link libpython (pyo3 without extension-module), so the
# test binary needs an rpath to the library directory of the Python that
# pyo3 builds against. PYO3_PYTHON names that interpreter explicitly.
PYTHON ?= python3
PYO3_PYTHON := $(shell command -v $(PYTHON))
PYTHON_LIBDIR := $(shell $(PYO3_PYTHON) -c 'import sysconfig; print(sysconfig.get_config_var("LIBDIR"))')

test:
	PYO3_PYTHON="$(PYO3_PYTHON)" RUSTFLAGS="-C link-arg=-Wl,-rpath,$(PYTHON_LIBDIR)" cargo test --no-default-features --locked
	PYTHONPATH="$(CURDIR)/python:$$PYTHONPATH" pytest tests/ -v

# Rust line and function coverage of src/, at 100%.
coverage-rust:
	PYO3_PYTHON="$(PYO3_PYTHON)" RUSTFLAGS="-C link-arg=-Wl,-rpath,$(PYTHON_LIBDIR)" cargo llvm-cov --no-default-features --locked --fail-under-lines 100 --fail-under-functions 100

lint:
	cargo clippy --all-targets -- -D warnings
	cargo fmt --check
	ruff check .
	ruff format --check python scripts tests examples

# Rust API docs with every rustdoc warning denied.
doc:
	RUSTDOCFLAGS="-D warnings" cargo doc --no-deps --no-default-features --locked

docs-site:
	python3 scripts/build_docs.py --strict

linkcheck:
	python3 scripts/check_links.py

# Spelling (codespell, from requirements/docs-lint.txt) and Markdown
# style (markdownlint-cli2, needs Node); the docs-lint.yml jobs.
docs-lint:
	codespell
	npx --yes markdownlint-cli2@0.23.3 "**/*.md"

FUZZ_SECONDS ?= 60
fuzz:
	mkdir -p fuzz/target/corpus
	cd fuzz && PYO3_PYTHON="$(PYO3_PYTHON)" RUSTFLAGS="-C link-arg=-Wl,-rpath,$(PYTHON_LIBDIR)" cargo +nightly fuzz run validators target/corpus corpus/validators -- -max_total_time=$(FUZZ_SECONDS)

demo:
	PATH="$(CURDIR)/.venv/bin:$$PATH" vhs .github/demo.tape

format:
	cargo fmt
	ruff format python scripts tests examples

clean:
	cargo clean
	rm -rf target/ dist/ build/ site/ *.so *.dylib *.egg-info
