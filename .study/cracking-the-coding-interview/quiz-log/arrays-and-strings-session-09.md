# Quiz Log — Arrays & Strings Session 9 (CHAPTER COMPLETE)

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.9 — String Rotation

Check if s2 is a rotation of s1 using exactly one isSubstring call.

### Learner's insight
- Independently found the classic trick: rotation of s1 is always a substring of s1+s1.
- Concerned about rotating n times / n substring calls — correctly rejected that (would use isSubstring n times).

### Attempt 1: `return s2 in s1+s1`
- Result: 9/13. Missing length guard → false positives on mismatched lengths:
  - `("ab","a")` → True but "a" can't be a rotation of "ab" (different length).
  - `("ab","abab")` → True but s2 is longer than original s1.
- Teaching: rotation preserves length → must check original lengths.

### Attempt 2: `return s2 in s1 and len(s1) == len(s2)` (check AFTER doubling)
- Result: 6/13 — WORSE. len(s1) is now 2× original, so all valid rotations fail (len(s1+s1) ≠ len(s2)).
- Teaching: check lengths BEFORE concatenating (guard is about the ORIGINAL strings).

### Attempt 3 (final): length guard first, then double
```python
def stringRotation(s1, s2):
    if len(s1) != len(s2):
        return False
    return s2 in (s1 + s1)
```
- Result: **ALL 14 PASS**.
- Runtime O(n) assuming isSubstring is O(A+B); space O(n) for doubled string.

### Book comparison
- Book: identical (length check + isSubstring(s1+s1, s2)), plus `len > 0` empty-string guard.
- Insight in book: s1 = xy, s2 = yx; yx is always a substring of xyxy. Same as mine.

## CHAPTER 1 COMPLETE — all 9 problems solved and tested.
- 1.1 Is Unique, 1.2 Check Permutation, 1.3 URLify, 1.4 Palindrome Permutation, 1.5 One Away, 1.6 String Compression, 1.7 Rotate Matrix, 1.8 Zero Matrix, 1.9 String Rotation.
- Next unit: Linked Lists (Ch 2, Tier 1).
