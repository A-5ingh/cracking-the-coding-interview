# Arrays and Strings — Condensed Notes

## Key ideas
- Array and string questions are often **interchangeable** — the same technique applies to both. A string is basically an array of characters.
- **Hash tables** are the #1 data structure in interviews: map keys → values for O(1) average lookup.
- Know three core structures cold: **hash tables, ArrayList (resizable array), StringBuilder**.
- Most problems reduce to: *frequency counting* (hash map/array), *two pointers*, *sliding window*, or *in-place pointer manipulation*.

## Details

### Hash tables
- Implementation: array of linked lists + a hash-code function. Steps:
  1. Compute key's hash code (an int/long).
  2. Map hash code to array index (e.g. `hash(key) % array_length`).
  3. At that index, a linked list holds key/value pairs (handles collisions).
- Lookup: compute hash → index → walk the linked list for the key.
- **Runtime:** worst case O(N) if collisions are bad; average O(1) with a good implementation.
- **Alternative:** balanced BST instead of linked list → O(log N) lookup, less space, iterate keys in order.

### ArrayList / resizable arrays
- Dynamic array that doubles in size when full. O(1) access.
- Doubling takes O(N) time but happens rarely → **amortized insertion O(1)**.
- Total copies to insert N elements: N/2 + N/4 + N/8 + … + 1 < N → O(N) total, O(1) each on average.
- Memory aid: walking a kilometer by taking half-steps (0.5 + 0.25 + 0.125…) never exceeds 1 km.

### StringBuilder — the O(xn²) trap
- Naive `String += w` in a loop: each concat copies the whole growing string.
  - Copy work: x + 2x + 3x + … + nx = **O(x·n²)** where x = string length, n = number of strings.
- **StringBuilder** keeps a resizable array of strings, copies to a string only at the end → **O(x·n)**.

## REVISION REFERENCE — String Compression (1.6)

### Core insight
- Compression needs CONSECUTIVE runs, NOT total character counts. A hashmap of totals is wrong — order matters. Use an i/j sliding window over consecutive chars.
- Per-run contribution to compressed output = **1 + len(str(count))** — the letter plus the digit(s). Handles counts ≥ 10 (a100 → 4 chars).

### Two-pass with early exit (the standard solution)
- Pass 1: walk s, for each run add `1 + len(str(count))` to `compress_len`. Cheap — integer math, no string building.
- If `compress_len >= len(s)` → return s immediately (never build).
- Pass 2: build the output string only when compression helps.
- O(n) time (2 passes still O(n)), O(n) space for output.

### Bug to remember
- BOTH passes must handle the final run when the loop ends (`if j == len(s): ...` guard). Pass 1 forgetting it made compress_len wrong (e.g. 0 for "aa") and broke early-exit decisions.

### SOLUTION NOTES (book vs mine, from post-solution review)
- **My solution:** two-pointer `i`/`j` window + two passes (count length, early-exit, build). O(n) time, O(n) space. Functionally equal to book's final answer — same formula `1 + len(str(count))`, same early exit.
- **Book's solution:** single pointer + **lookahead** — `if (i + 1 >= length or s[i] != s[i+1])`. No `i = j` reset, no separate final-run guard (lookahead catches it naturally). Extracts `countCompression()` helper.
- **Gap:** two-pointer needs more state (i, j, count, reset) — the source of the final-run bug. Single-pointer lookahead is the cleaner idiom for consecutive-run problems.
- **Pattern name:** lookahead run-detection. Reuse for: run-length encoding, "compress/decompress", any consecutive-element grouping.

## REVISION REFERENCE — One Away (1.5)

### The two-pointer-with-one-shift pattern
- Skeleton: `abs(len diff) > 1` → False. Then two pointers + edit budget.
- Pointer rules (memorize these three):
  1. **Chars match** → advance both pointers.
  2. **Chars differ, equal lengths** (replace) → advance both pointers, +1 edit.
  3. **Chars differ, lengths differ by 1** (insert/remove) → advance ONLY the longer string's pointer, +1 edit. This is the "shift" that realigns.
- Zero edits is allowed — the final check is `edits <= 1`, never `edits == 1`.
- O(n) time, O(1) space.

### Pitfalls hit
- Index-by-index comparison breaks on insert/remove because the strings misalign — must allow one skip.
- Infinite loop: forgetting to advance pointers on the MATCH case (only advancing on mismatch).
- Check test expectations too: "pale"→"plea" is genuinely TWO edits (rotation), not one.

### When this pattern recurs
- Any "compare two strings/arrays with one allowed difference" problem (edit distance lite, subsequence checks).

### SOLUTION NOTES (book vs mine, from post-solution review)
- **My solutions:** length-diff bail + two-pointer walk with edit budget (branch on equal/different lengths). Passed all tests.
- **Book's solutions:** (1) split into `oneEditReplace` + `oneEditInsert` helpers; (2) merged single method that picks shorter/longer, advances the longer string's pointer on mismatch (equivalent to mine).
- **Verdict:** functionally equivalent — same O(n) time, O(1) space, same "advance only the longer pointer on mismatch" core.
- **Gap:** the book's length-dispatch approach (`==` → replace, `+1`/`-1` → insert) is cleaner to read than my mid-loop `if len(ip)==len(op)` branch inside the while. Also the book notes the runtime is O(n) where n = SHORTER string — a nice precision I didn't state.
- **Pattern name:** two-pointer with one allowed shift (single-pass edit-distance-lite).

## REVISION REFERENCE — Palindrome Permutation (1.4)

### The rule
- A permutation of a palindrome exists iff **at most ONE character has an odd count**.
- Why: palindrome reads same forward/backward → every letter needs a twin on the opposite side; only the middle (odd-length strings) can be unmatched.
- 0 odd counts → fine (even length, e.g. "aabb"); 1 odd count → that letter is the middle (e.g. "aab" → "aba"); 2+ odd counts → impossible (only one middle seat).

### Concept clarifications
- Permutation = rearrangement of letters (word scramble). Not adding/removing letters.
- Reversing a string is NOT a test for permutation-of-palindrome — it's the definition of a palindrome. Only already-palindromic strings reverse to themselves.
- "Is it a permutation of a palindrome" = "does at least ONE shuffle form a palindrome?"

### Solution
- Count chars (dict), count how many have odd frequency, return `odd_count <= 1`.
- O(n) time, O(1) space (dict bounded by alphabet).
- Handle spaces/case: `s.lower()` and strip spaces — state the assumption explicitly in interviews.
- Bonus: XOR toggle — `checker ^= 1 << (ord(c) - ord('a'))` flips each letter's bit; at end count set bits (`bin(checker).count("1")`) — odd counts = set bits. ≤1 → true.

### SOLUTION NOTES (book vs mine, from post-solution review)
- **My solutions:** dict count → odd_count <= 1; XOR bit-toggle → count set bits. Both correct, O(n)/O(1).
- **Book's solutions:** 3 variants — (1) hash table count + checkMaxOneOdd; (2) incremental countOdd tracking while building; (3) bit vector + the elegant **`bitVector & (bitVector - 1) == 0`** trick to check "exactly one bit set" (instead of counting bits like I did).
- **Verdict:** my dict solution ≈ book's solution #1 exactly. My XOR version is functionally the book's solution #3 but I counted set bits with `bin().count()`; the book checks single-bit-set with `(x & (x-1)) == 0` — a famous bit trick worth memorizing.
- **Gap:** the `(n & (n-1)) == 0` trick is the one new thing — use it whenever "is exactly one bit set" comes up. Also: book maps non-letters to -1 and skips them, a cleaner way to ignore spaces than my `.replace(" ", "")` (which only handles spaces, not punctuation).
- **Pattern name:** odd-count check via parity; bit-toggle / bitmask parity.

## REVISION REFERENCE — Check Permutation (1.2)

### Existence ≠ counts (THE lesson)
- A permutation means the **same multiset**: same letters AND same counts. Checking "does each char exist in the other string" is wrong — it ignores how many of each.
- Counterexample that passes existence checks but fails: `"aab"` vs `"abb"` — every letter exists in both, but counts differ (a×2,b×1 vs a×1,b×2).
- Even symmetric existence (loop s1 then loop s2) fails — it only proves the strings share the same SET of letters.
- Fail-fast test to always include: `("aab","abb")` → False. Also length guard `len(s1) != len(s2)`.

### Two correct solutions
1. **Sort & compare (O(n log n))**: `sorted(s1) == sorted(s2)`. Simple, hard to get wrong.
2. **Frequency count (O(n))**: count chars of s1 in dict/array, walk s2 decrementing; if a count is missing or goes negative → False. Space O(1) (alphabet-bounded).

### Complexity trap
- `c in s2` inside a loop is **O(n·m) worst case** (substring scan per char), NOT O(n).
- Good interview answer: "Sorting gives O(n log n); a frequency count gives O(n) if performance matters."

### Python `in` operator on strings
- `c in s2` on a string is a substring search, O(m) worst case. On a set/dict it's O(1). Don't conflate the two.

### SOLUTION NOTES (book vs mine, from post-solution review)
- **My solutions:** sort-compare `sorted(s1)==sorted(s2)` and freq-count via dict. Both correct.
- **Book's solutions:** identical two — sort & compare (book calls it "clean, simple, easy to understand... may be superior in a practical sense") and char-count array (book uses `int[128]`, decrement-on-walk, return false if any count < 0). Book also emphasizes ASKING the interviewer about case sensitivity and whitespace before coding.
- **Verdict:** functionally identical. My dict approach = book's `int[128]` approach (mine is alphabet-bounded dict; book's is fixed ASCII array — both O(1) space).
- **Gap:** I didn't ask the clarifying questions (case-sensitive? whitespace significant?) before coding. In a real interview, state assumptions: "I'm assuming ASCII, case-sensitive, whitespace significant."
- **Pattern name:** frequency-count / multiset comparison.

## Common pitfalls
1. `+=` string concatenation in a loop → quadratic. Use StringBuilder.
2. Hash table with `N` as both array length and key count → confusing; keep variables distinct.
3. Forgetting worst-case O(N) hash collisions when asked "worst case".
4. Index/off-by-one errors when editing strings in place (URLify, rotations).

## Problems in this chapter (try before looking at solutions)
| # | Problem | Key technique | Expected runtime |
|---|---|---|---|
| 1.1 | Is Unique | boolean array / char set (or bit vector, or sort) | O(N) or O(N log N) |
| 1.2 | Check Permutation | char count array (assume ASCII) | O(N) |
| 1.3 | URLify | in-place two-scan: count spaces, edit back-to-front | O(N) |
| 1.4 | Palindrome Permutation | count chars; at most one odd count allowed | O(N) |
| 1.5 | One Away | two pointers with one edit budget | O(N) |
| 1.6 | String Compression | build with StringBuilder, check length first | O(N) |
| 1.7 | Rotate Matrix | layer-by-layer, 4-way swap | O(N²) |
| 1.8 | Zero Matrix | mark zero rows/cols with first-row/first-col flags | O(MN) |
| 1.9 | String Rotation | `s2` is substring of `s1+s1` | O(N) |

## ELI5
Think of a hash table as a coat-check: each coat (value) gets a ticket number (hash) that tells you the exact hook (index) to find it. A good hash spreads coats evenly so you almost always find yours instantly — O(1). If everyone's ticket points to the same hook (collision), you have to dig through a pile — O(N). StringBuilder is like writing on a whiteboard (append freely) vs string `+=` which is like copying the whole sentence to a fresh piece of paper every time you add one word.

## REVISION REFERENCE — Is Unique (1.1)

### Three solutions ladder (in order of sophistication)
1. **Brute force pairwise (O(n²), O(1))**: nested loop `j = i+1`. THE answer when "no additional data structures" is the constraint. Don't throw it away — it's legit for that follow-up.
2. **Set/hash presence (O(n), O(1))**: `seen = set()`, return False if char already in set. Simpler than counting — you only need seen-ness, not counts.
3. **Bit vector (O(n), O(1))**: one integer holds 26 booleans (lowercase a–z). `bit = 1 << (ord(c) - ord('a'))`; `checker & bit` checks, `checker |= bit` sets.

### Space complexity gotcha
- Hash map over characters is **O(1) space, not O(n)** — the dict is bounded by the alphabet (128/256/65536 keys), independent of string length. Only grows with the number of DISTINCT values, which is capped.

### The bit-vector mental model (understand, don't memorize)
- Bit = a light switch (on/off). An integer = a row of switches. Position 0 is rightmost.
- Letter → switch number: `ord(c) - ord('a')` gives a=0, b=1, …, z=25.
- `1 << n` = the number with exactly the nth switch on (e.g. `1 << 2` = `000100`).
- `checker & bit` non-zero ⇒ that switch already on ⇒ char seen before ⇒ duplicate.
- `checker |= bit` ⇒ flip that switch on (harmless to others).
- Trace "abca": set c→set b→set a→check a ⇒ collision → False.
- **Pattern to reuse:** small fixed set of booleans (26 letters, flags, masks) ⇒ pack into integer bits. Reappears in Bit Manipulation (Ch 5) and DP bitmasks.
- **Caveat to state in interviews:** assumes lowercase a–z; for full ASCII use a 128-bit structure or bool array of size 128.

### SOLUTION NOTES (book vs mine, from post-solution review)
- **My solutions:** brute force O(n²), then freq-dict O(n), then bit-vector O(n)/O(1). All correct.
- **Book's solutions:** identical three options — O(n²) brute force, bit vector using `checker & (1 << val)`, and (as the "no extra structures" fallback) O(n²) pairwise OR sort O(n log n).
- **Verdict:** my bit-vector matches the book's exactly (same `checker & (1<<val)` / `checker |= (1<<val)`). I also mentioned the set-based O(n) solution which the book doesn't feature (it jumps straight to the bit vector) — that's a legitimately good alternative for the non-constrained case.
- **Gap:** none functionally. Interview polish: state the ASCII assumption explicitly ("I'm assuming extended ASCII, 256 chars") before coding.
- **Pattern name:** bit-vector set / "boolean set packed into an int."
