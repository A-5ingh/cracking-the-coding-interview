# Quiz Log — Arrays & Strings Session 1

**Date:** 2026-08-02
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.2 — Check Permutation

Given two strings, decide if one is a permutation of the other.

### Attempt 1
Learner wrote existence-check loop (`c not in s2`), no length guard.
- Result: FAIL on `("abc","aabbcc")` and `("ab","aab")` (counts not checked), PASS 4/6.
- Complexity claimed: O(n) time / O(n) space.
- Feedback: existence ≠ counts; `c in s2` is O(m) so time is O(n·m); space is actually O(1).
- Teaching note: permutation = same multiset (letters AND counts). Added length guard needed.

### Attempt 2
Added `if s1 != s2` (meant as length check — equality check instead).
- Result: FAIL 4/7 — valid permutations `("abcde","edcba")`, `("aab","aba")` rejected.
- Feedback: `s1 != s2` is equality, not length. Correct guard is `len(s1) != len(s2)`.
- Complexity now stated correctly: O(n²) time, O(1) space (self-corrected).

### Attempt 3
Fixed to `len(s1) != len(s2)`, kept existence loop.
- Result: FAIL 1/7 — `("aa","ab")` returns True. Same letters, different counts.
- Feedback: still counts bug. Hint given: frequency table approach → O(n).

### Attempt 4
Symmetric existence check (loop s1 then loop s2).
- Result: PASS 9/9 on initial suite, but FAIL on `("aab","abb")` and `("xxy","xyy")`.
- Feedback: symmetric existence still ignores counts — same set of letters ≠ same multiset.

### Attempt 5 (learner proposal): Sort and compare
`return sorted(s1) == sorted(s2)`
- Result: **PASS 11/11.**
- Complexity: O(n log n) time, O(1)/O(n) space.
- Discussion: sorting is correct and clear; frequency counting is the O(n) optimal. Learner should mention both in an interview.

## Key takeaways recorded for revision
- Permutation check = compare MULTISETS: letters AND counts, not just existence.
- `c in s2` inside a loop is O(n·m), not O(n).
- Two valid solutions: frequency count O(n) / sort-compare O(n log n).
- Existence ≠ counts — the core lesson of this problem.
