# Quiz Log — Arrays & Strings Session 5

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.6 — String Compression

Compress runs of repeated chars (aabcccccaaa → a2b1c5a3). Return original if compressed isn't smaller.

### Attempt 1 (learner): sliding i/j window, build-then-decide
- Correct run compression logic; result: passed all real cases (2 test-expectation errors were MY mistakes, not the code's).
- Caught own hashmap idea as wrong: order matters, must be CONSECUTIVE runs. Good self-correction.
- Note given: early-exit could avoid building the string entirely.

### Concept teaching: compute compressed length without building
- Probing: per-run contribution = 1 + len(str(count)). Multi-digit counts (a100 → 4 chars).
- Learner asked "if I compute length first, how do I build the string — do it again?" — YES. Two passes is the standard solution. O(n) either way; pass 1 is cheap integer math.

### Attempt 2 (learner): two-pass with early exit
- Pass 1 computes compress_len via runs × (1 + len(str(count))); early-exit if >= len(s). Pass 2 builds.
- Result: FAIL 8/12 — pass 1 never counted the FINAL run (no `j == len(s)` guard like pass 2 had), so compress_len was 0 for "aa" → wrong early-exit decisions. Learner traced it.
- Probe: "where does the last run get added in pass 1?"

### Attempt 3 (learner): added final-run guard to pass 1
- Result: **ALL 12 PASS** (incl. 100 a's → a100, "aa" → "aa", "aabb" → "aabb").
- O(n) time, O(n) space. Early-exit avoids building for non-compressible inputs.

## Key takeaways recorded for revision
- Compression needs CONSECUTIVE runs (i/j window), not total counts (hashmap) — order matters.
- Per-run compressed length = 1 + len(str(count)) — handles multi-digit counts.
- Two-pass pattern: pass 1 estimate (cheap), early exit, pass 2 build only if needed.
- Bug to remember: BOTH passes must handle the final run when the loop ends (j == len(s) guard).
- My test-expectation errors (pale/plea, aabbaa, aaabbbccc) — lesson to verify expectations too.
