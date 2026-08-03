# Arrays and Strings — Notes (CHAPTER 1 COMPLETE ✅)

## Core toolkit
- Arrays ⇄ strings **interchangeable** — same techniques.
- 3 structures to know cold: **hash table, ArrayList, StringBuilder**.
- Problems reduce to: **frequency count, two pointers, sliding window, in-place edit**.

## Hash table
- Array of linked lists + hash fn: hash → `hash % length` → list at index (collisions).
- Lookup: **avg O(1)**, worst O(N) (bad collisions).
- BST alternative → O(log N) lookup, sorted keys.
- Memory: coat-check — ticket number → exact hook.

## ArrayList
- Doubles when full. **Amortized insert O(1)** (occasional O(N) copy amortized).
- N/2 + N/4 + … + 1 < N total copies.
- Memory: half-steps 0.5+0.25+0.125… never reach 1 km.

## StringBuilder
- `str += w` in loop copies whole string each time → **O(x·n²)**.
- StringBuilder: append to buffer, copy once → **O(x·n)**.
- Use whenever **building** a string.

---

## 1.1 Is Unique — solutions ladder
| Approach | Time | Space | Use when |
|---|---|---|---|
| Pairwise `j=i+1` | O(n²) | O(1) | **no extra structures allowed** |
| Set presence | O(n) | O(1) | default |
| Bit vector | O(n) | O(1) | lowercase a–z |

- Bit vector: `bit = 1 << (ord(c)-ord('a'))`; `checker & bit` = **check**, `checker |= bit` = **set**.
- **Space trap:** dict over chars = O(1) space (bounded by alphabet), NOT O(n).
- Pattern: small fixed boolean set → pack into int. Recurs in Ch5/DP bitmasks.
- State in interview: "assuming ASCII".
- Book = identical (same bit ops). I added the set version (book skips to bit vector). ✓

## 1.2 Check Permutation
- **Existence ≠ counts.** Same multiset = letters AND counts.
- Kills "existence" answers: `("aab","abb")` → False. Always include this test.
- Solutions:
  1. **Sort**: `sorted(s1)==sorted(s2)` — O(n log n), clean.
  2. **Freq count**: count s1, decrement on s2, negative → False — O(n), O(1).
- `c in s2` in loop = **O(n·m)** (substring scan), not O(n).
- Gap: ask first — case-sensitive? whitespace? ("I assume ASCII, case-sensitive.")
- Book = identical (sort + `int[128]` count). ✓

## 1.4 Palindrome Permutation
- Rule: **at most ONE odd count.**
- Why: every letter needs a twin; only middle unmatched.
- 0 odds (even len) ✓, 1 odd (odd len, it's the middle) ✓, 2+ ✗.
- Solutions: dict count → `odd_count <= 1`. Or **XOR toggle** bits → count set bits.
- **Book trick:** `(n & (n-1)) == 0` = "exactly one bit set" (cleaner than counting).
- Ignore non-letters via map→-1 (book), not just `.replace(" ","")`.

## 1.5 One Away
- **Two-pointer, one allowed shift.** `abs(len diff) > 1` → False.
- Pointer rules (memorize):
  1. **Match** → advance both.
  2. **Diff, equal len** (replace) → advance both, +1 edit.
  3. **Diff, len diff 1** (insert/remove) → advance **only the longer**, +1 edit.
- **Zero edits allowed** → check `edits <= 1`, never `== 1`.
- Book dispatches by length (`==`→replace, `±1`→insert) — cleaner than mid-loop branch. Runtime = O(shorter).
- Pitfalls: index-by-index breaks (shift); forgetting to advance on **match** = infinite loop; verify test expectations ("pale"→"plea" is 2 edits).

## 1.6 String Compression
- **Consecutive runs** (i/j window), NOT total counts — hashmap is wrong, order matters.
- Per-run length: **1 + len(str(count))** (handles a100 → 4 chars).
- Two-pass: pass 1 compute `compress_len` (cheap) → `>= len(s)`? return s → pass 2 build.
- **Bug:** both passes need final-run guard (`j == len(s)`); pass 1 without it → wrong early-exit.
- Book: single pointer + **lookahead** `if (i+1>=len or s[i]!=s[i+1])` — no `i=j` reset, catches last run naturally. Cleaner idiom for run problems.
- Pattern: **lookahead run-detection** (RLE, compress, grouping).

## 1.3 URLify
- **In-place string growth → edit BACKWARDS.** Forward editing overwrites unread chars.
- Two pointers both at end: `i = trueLength-1` reads content, `j = len-1` writes output.
- Space → write `%20` **reversed** (`0`,`2`,`%`) since filling backwards.
- Buffer size = **trueLength + 2·spaceCount** (each space adds 2 chars). Oversized buffer → junk at front.
- O(n) time, O(1) space.

## Matrix basics (Python)
- `m[r][c]` = row r, col c. `len(m)` = rows, `len(m[0])` = cols.
- Column: fix c, vary r.
- **Init trap:** `[[0]*n]*n` → all rows are the SAME list (`b[0] is b[1]` True). Reassigning `b[0]=[...]` hides it; mutating `b[0][0]=x` changes all rows. Always `[[0]*n for _ in range(n)]`.
- Rotation swaps dimensions (A×B → B×A) → **in-place requires square N×N**.

## 1.7 Rotate Matrix
- Rotation formula: `(r, c)` → `(c, n-1-r)`.
- Recipe: **transpose + reverse each row** = 90° clockwise.
- Transpose in place: swap `m[r][c] ↔ m[c][r]` with **triangle bounds `range(r+1, n)`** — each pair visited once, no double-swap, diagonal skipped.
- Copy version = O(n²) space; in-place = **O(1)**. Time O(n²).
- Python: `a, b = b, a` tuple swap; `row.reverse()`.

## 1.8 Zero Matrix
- O(m+n) version: `rows`/`cols` **sets** of indices → scan, zero flagged rows, zero flagged cols. O(m·n) time.
- **O(1) trick: first row + first col = marker scratch space.**
  - Interior zero at (r,c), r≥1,c≥1 → `ma[r][0]=0` (row flag), `ma[0][c]=0` (col flag).
  - Zero interior rows/cols from markers (r≥1, c≥1 only).
  - **Zero first row/col LAST** (they hold the markers).
- Two booleans `row0_has_zeros` / `col0_has_zeros` — **independent, never nest** (first-col-only zeros get skipped otherwise).
- Don't write into marker row/col while reading them (pass pollutes its own markers → over-zero).
- Pattern: **matrix as its own scratch space.**

## 1.9 String Rotation
- **The trick:** a rotation of s1 is always a substring of **s1 + s1** → `s2 in s1+s1` (one isSubstring call).
- Why: s1 = xy, rotation s2 = yx; yx always appears in xyxy.
- **Guard: check `len(s1) == len(s2)` BEFORE doubling** (rotation preserves length; checking after doubling compares 2n vs n).
- Book also guards empty string (`len > 0`).
- O(n) time (isSubstring O(A+B)), O(n) space (doubled string).

---

## Quick lookup
| # | Technique | Runtime |
|---|---|---|
| 1.1 Is Unique | set / bit vector / sort | O(n) |
| 1.2 Check Permutation | sort or freq count | O(n log n) / O(n) |
| 1.3 URLify | edit backwards, 2-scan | O(n) |
| 1.4 Palindrome Perm | ≤1 odd count | O(n) |
| 1.5 One Away | two-pointer, 1 shift | O(n) |
| 1.6 String Compression | runs + early exit | O(n) |
| 1.7 Rotate Matrix | layer 4-way swap | O(n²) |
| 1.8 Zero Matrix | first row/col flags | O(MN) |
| 1.9 String Rotation | `s2 in s1+s1` | O(n) |

## Common pitfalls
1. `+=` in loop → quadratic. Use StringBuilder.
2. Two inputs, one N → mixing sizes.
3. Forget worst-case hash O(N) collisions.
4. Off-by-one on in-place string edits.
