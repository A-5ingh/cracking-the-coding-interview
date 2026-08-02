# Quiz Log — Arrays & Strings Session 4

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.5 — One Away

Check if two strings are one edit (insert / remove / replace) away.

### Approach (learner, correct skeleton)
- Length diff > 1 → False (fail fast).
- Length equal → replace; length differs by 1 → insert/remove.

### Attempt 1: index-by-index mismatch counting
- Result: FAIL 6/12. Two bugs:
  1. `return d == 1` rejected zero-edit cases ("pale","pale", "","", "","a").
  2. Index-by-index comparison ignores the SHIFT insert/remove creates ("pales"/"pale", "pale"/"ple").
- Teaching: insert/remove shifts alignment — pointers must allow one skip.

### Attempt 2 (self-taught): two-pointer draft
- Learner reproduced a two-pointer solution; caught the infinite loop themselves: in the equal-length branch, pointers only advanced on MISMATCH, so a match never changed loop state → infinite loop. Good self-diagnosis.
- Probing (per updated skill rule — no full answers unless asked):
  - Q: pointer rules for match / replace / insert-remove?
  - A (learner): match → advance both; replace → advance both; insert/remove → advance only the longer.
  - Refined rule 3: only the LONGER string's pointer advances (the shift).

### Attempt 3: fixed two-pointer
- Result: 12/13, with the 1 "failure" being an incorrect test expectation on my side ("pale","plea" is genuinely two edits — False is correct). Re-ran with corrected expectation: **ALL 13 PASS.**
- Complexity: O(n) time, O(1) space. Stated by learner.

### Interview-polish notes given
- Equal-length `edits > 1` mid-loop is a harmless early-exit (redundant with final return).
- Branching on length is clear and interview-acceptable; unifying branches is optional.
- Lesson: verify test expectations too — "pale"→"plea" needs two edits (rotation).

## Key takeaways recorded for revision
- Two-pointer with one allowed shift solves insert/remove alignment.
- Zero edits is allowed — don't require exactly one mismatch.
- Rule: match → advance both; replace (equal len) → advance both; insert/remove → advance only the longer.
