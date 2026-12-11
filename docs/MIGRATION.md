<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migrating to pain001-fast

This guide explains how existing `pain001` deployments and standalone Python
payment pipelines adopt `pain001-fast`.

## From `pain001` built-in Python validators

No code changes are required for single-field validation:

1. Install the matching suite version of `pain001-fast` from GitHub Releases
   (wheel or signed git tag `v0.0.97`).
2. `pain001`'s `validate_iban_safe`, `validate_bic_safe` and `is_valid_charset`
   detect `pain001_fast` at import time and delegate automatically.
3. Uninstalling `pain001-fast` restores `pain001`'s pure-Python validators with
   identical verdicts and error strings.

## Adopting parallel batch validation

Pipelines validating lists of payment dictionaries before XML generation can
replace Python loops with `validate_payment_batch`:

```python
from pain001_fast import validate_payment_batch

summary = validate_payment_batch(records)
if not summary["valid"]:
    raise ValueError(summary["errors"])
```

`validate_payment_batch` validates records across Rayon worker threads (sized
via `RAYON_NUM_THREADS` when set), computes per-currency control sums and flags
exact duplicate payment records.
