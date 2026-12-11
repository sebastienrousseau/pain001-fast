#!/bin/bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
set -euo pipefail
cd "${SRC:?}/pain001-fast"
: "${OUT:?}"

(cd fuzz && cargo fuzz build -O)
triple="$(rustc -vV | sed -n 's/^host: //p')"
cp "fuzz/target/${triple}/release/validators" "${OUT}/validators"
if [ -d fuzz/corpus/validators ]; then
  zip -jq "${OUT}/validators_seed_corpus.zip" fuzz/corpus/validators/*
fi
