# Quiz Log — Arrays & Strings Session 7

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.7 — Rotate Matrix

Rotate an N×N matrix 90° clockwise, in place.

### Refresher taught (learner flagged weak on matrices)
- Matrix = list of lists; `m[r][c]` = row r, col c.
- Column = fix c, vary r.
- **Init trap:** `[[0]*n]*n` aliases all rows to ONE list (verified by learner executing: `b[0] is b[1]` → True). Always `[[0]*n for _ in range(n)]`. Reassigning `b[0]=[...]` hides the bug; mutating `b[0][0]=x` reveals it (all rows change).
- Square vs rectangular: rotation swaps dimensions (A×B → B×A), so in-place REQUIRES N×N. Learner asked this — good clarifying question.
- Rotation formula: `(r, c)` → `(c, n-1-r)`.

### Attempt 1: transpose + reverse into a COPY
- `out` matrix, correct results, ALL 4 PASS.
- Learner claimed space O(n) — corrected: allocating full N×N copy = **O(n²) space**. The "in place" constraint was the real ask.

### Probing toward in-place
- Transpose `m` itself; double-swap risk if looping full square.
- Learner asked "do we track swapped pairs?" — answered: no, use triangle bound `range(r+1, n)` so each pair visited once. Diagonal no-op skipped.

### Attempt 2: in-place transpose + row reverse
- `range(r, ...)` first (includes diagonal no-ops — harmless), corrected to `range(r+1, ...)`.
- Result: **ALL 4 PASS** (incl. 1×1, 2×2, 3×3, 4×4). Verified original is mutated (in-place confirmed).
- Complexity: O(n²) time, **O(1) space** — correct.
- Polish: Python tuple-swap `a, b = b, a` and `m[r].reverse()`.

## Key takeaways recorded for revision
- Matrix init: list comprehension, not `*n` aliasing.
- In-place requires square matrix (rotation swaps dimensions otherwise).
- Rotation = transpose + reverse each row (or layer-by-layer 4-way swap).
- Triangle bounds `range(r+1, n)` to avoid double-swap on transpose.
- Copy version = O(n²) space; in-place = O(1).
