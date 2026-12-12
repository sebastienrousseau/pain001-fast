# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT

class Pain001Fast < Formula
  desc "Native Rust IBAN, BIC, character-set and batch validation for pain001"
  homepage "https://github.com/sebastienrousseau/pain001-fast"
  url "https://github.com/sebastienrousseau/pain001-fast/archive/refs/tags/v0.0.98.tar.gz"
  version "0.0.98"
  license any_of: ["Apache-2.0", "MIT"]

  depends_on "rust" => :build
  depends_on "python@3.12"

  def install
    python3 = Formula["python@3.12"].opt_bin/"python3.12"
    system python3, "-m", "pip", "install", *std_pip_args(build_isolation: false), "."
  end

  test do
    python3 = Formula["python@3.12"].opt_bin/"python3.12"
    system python3, "-c", "import pain001_fast; assert pain001_fast.validate_iban('DE89370400440532013000')"
  end
end
