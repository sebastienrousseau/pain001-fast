# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Standard Unix installation contract honoring PREFIX and DESTDIR.

include Makefile

PREFIX ?= /usr/local
DESTDIR ?=
DOCDIR := $(DESTDIR)$(PREFIX)/share/doc/pain001-fast

.PHONY: install uninstall

install:
	install -d "$(DOCDIR)"
	install -m 0644 README.md CHANGELOG.md LICENSE LICENSE-APACHE LICENSE-MIT docs/packaging.md "$(DOCDIR)/"

uninstall:
	rm -rf "$(DOCDIR)"
