# Quiz Log — Arrays & Strings Session 2

**Date:** 2026-08-02
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.1 — Is Unique

Determine if a string has all unique characters. Follow-up: no additional data structures.

### Attempt 1: Brute force pairwise comparison
```python
for i in range(len(s)):
    for j in range(i+1, len(s)):
        if s[i] == s[j]: return False
return True
```
- Result: PASS 8/8. Complexity correct: O(n²) time, O(1) space.
- Feedback: solid first-pass answer; this IS the answer to the "no data structures" follow-up.

### Attempt 2: Hash map counting
```python
freq = {}
for c in s: ...
```
- Result: PASS 8/8. O(n) time correct.
- Feedback: space is O(1), NOT O(n) — dict is bounded by alphabet size (max ~256 ASCII / 65536 Unicode), doesn't grow with string length.
- Refined to set-based presence check (don't need counts, just seen-ness).

### Attempt 3 (taught): Bit vector
```python
checker = 0
for c in s:
    bit = 1 << (ord(c) - ord('a'))
    if checker & bit: return False
    checker |= bit
return True
```
- Result: PASS 10/10 (set and bit versions).
- Complexity: O(n) time, O(1) space — packs 26 booleans into one integer.
- Deep-dive taught (5 levels): bits as switches, letter→switch-number via `ord(c)-ord('a')`, `1 << n` builds single-bit numbers, `&` = check, `|` = set, full trace of "abca".
- Caveat noted: assumes lowercase a-z; ASCII needs 128-bit (bool array common alternative).

## Key takeaways recorded for revision
- Brute force O(n²) is the legit answer when no extra structures allowed.
- Space complexity of hash map over chars is O(1), not O(n) — bounded by alphabet.
- Bit-vector pattern: small fixed set of booleans → pack into an integer (26 letters = 26 bits).
- `&` checks a bit, `|` sets a bit, `1 << k` = "the bit at position k".
