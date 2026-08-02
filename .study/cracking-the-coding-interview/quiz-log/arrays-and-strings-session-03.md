# Quiz Log — Arrays & Strings Session 3

**Date:** 2026-08-03
**Unit:** arrays-and-strings
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 1.4 — Palindrome Permutation

Check if a string is a permutation of a palindrome (ignore spaces and case).

### Concept teaching (before coding)
- Learner was confused about what "permutation of a palindrome" means.
- Taught: permutation = rearrangement (word scramble, same letters); question = "does AT LEAST ONE shuffle form a palindrome?"
- Disabused misconception: "reversing any string gives a palindrome" — reversing is the definition of a palindrome, not a test. Only strings already palindromic reverse to themselves.
- Built the odd-count rule from examples: "carrace" → 1 odd (e), "abc" → 3 odds, "aabbcd" → 2 odds. Rule: at most ONE odd count.
- Answered learner's question: even-length strings can have 0 odd counts (e.g. "aabb"); odd-length strings must have ≥1 odd count (sum of counts = odd length needs odd number of odd terms). Two+ odd counts = impossible (only one middle seat).

### Solution
```python
def palindromePermutation(s):
    seen = {}
    s = s.lower().replace(" ", "")
    for c in s:
        seen[c] = seen.get(c, 0) + 1
    odd_count = sum(1 for c in seen if seen[c] % 2 == 1)
    return odd_count <= 1
```
- Result: **PASS 14/14** (incl. "Tact Coa", "A man a plan a canal Panama", edge cases "" and single char).
- Complexity: O(n) time, O(1) space (bounded by alphabet). Learner stated both correctly.

### Interview-polish notes given
- `replace(" ", "")` only strips literal spaces; state the assumption, or use `c.isalnum()` filter.
- Bonus: XOR bit-toggle version (flip bit per char, count set bits) — extension of Is Unique's bit-vector trick.

## Key takeaways recorded for revision
- Permutation of a palindrome exists iff at most ONE char has an odd count.
- Odd-length string must have ≥1 odd count; even-length can have 0; 2+ odds → impossible.
- Reversing a string is NOT a test — it's the definition of a palindrome.
