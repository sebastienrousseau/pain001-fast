# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
Name:           python-pain001-fast
Version:        0.0.97
Release:        1%{?dist}
Summary:        Native Rust IBAN, BIC and batch validation for pain001
License:        Apache-2.0 OR MIT
URL:            https://github.com/sebastienrousseau/pain001-fast
Source0:        %{url}/archive/v%{version}/pain001-fast-%{version}.tar.gz
BuildRequires:  cargo >= 1.89
BuildRequires:  maturin
BuildRequires:  python3-devel >= 3.11

%description
Native Rust (PyO3 abi3) extension providing IBAN, BIC, restricted-character-set
and parallel payment batch validation for the pain001 ISO 20022 suite.

%prep
%autosetup -n pain001-fast-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%files
%license LICENSE LICENSE-APACHE LICENSE-MIT
%doc README.md
%{python3_sitearch}/pain001_fast*
