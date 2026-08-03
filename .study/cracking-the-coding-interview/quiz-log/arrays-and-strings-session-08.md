# Quiz Log — Arrays & Strings Session 8

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.8 — Zero Matrix

M×N matrix; any cell == 0 → zero its whole row and column.

### Attempt 1 (learner): sets of row/col indices
- `rows`/`cols` sets (dicts used as sets), scan → zero rows → zero cols.
- Result: ALL 9 PASS. O(m·n) time, O(m+n) space. Correct, stated complexity right.
- Polished: use Python `set()` not dict-as-set.

### O(1) space follow-up (the interview challenge)
First-row/first-column as marker scratch space.

### Attempt 2: markers + booleans, incomplete pass 2
- Learner correctly identified pass 2 wasn't zeroing from markers. Empty second loop.
- Marked interior zeros to `ma[0][c]` / `ma[r][0]`; booleans for first row/col.
- Result: 8/10 — two bugs:
  1. Zero in FIRST ROW didn't flag its column (guard `r != 0 and c != 0` skipped it).
  2. Pass 2 pollutes its own markers: zeroing a row-0 cell made `ma[0][1]==0` read as a "col 1 bad" marker → over-zeroing (`[[0,2],[3,4]]` → all zeros).

### Attempt 3: nested col0 inside row0 + wrong indices
- Used `ma[1][c]`/`ma[r][1]` instead of `ma[0][c]`/`ma[r][0]`. Zeroed row 0 before reading column markers (destroys them). Nested `col0` inside `row0`.
- Result: 4/8.

### Attempt 4: fixed indices + ordering
- Pass 2 (marker-based interior zeroing) moved BEFORE first-row/col zeroing. Correct indices.
- Result: 9/9, but latent bug: `col0` still nested in `row0` → first-column-only zero skipped (`[[1,2],[0,4]]` → `[[1,2],[0,0]]`, col 0 not zeroed). Verified real with a targeted test.

### Attempt 5: un-nested booleans
- Separate `if row0_has_zeros` and `if col0_has_zeros`.
- Result: **ALL 12 PASS** (incl. first-row-only, first-col-only, rectangular, interior, all-zeros).
- Complexity: O(m·n) time, **O(1) space** — matches book's final solution.

### Book comparison
- Book's O(1) solution = identical 5-step structure: check first row/col → mark interior in first row/col → nullify rows → nullify cols → nullify first row/col LAST. Learner derived it independently.
- Book also offers O(MN) bool-matrix and O(N) row/col bool arrays versions.

## Key takeaways recorded for revision
- Markers in first row/col; first row/col = scratch space (O(1) space trick).
- First row/col must be zeroed LAST (they hold markers).
- Two booleans for first row/col are INDEPENDENT — don't nest.
- Interior zeroing reads markers; don't write into marker row/col while reading them.
- Pattern: in-place flag matrix / "use the matrix as its own scratch space."
