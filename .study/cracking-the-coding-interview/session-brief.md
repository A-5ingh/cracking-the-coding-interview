# Session Brief — Cracking the Coding Interview

> Regenerated at the end of each session. This is the ONLY file a new session reads to resume.
> Keep under ~50 lines.

## Where we are
- **Current unit:** Arrays & Strings (Tier 1, in progress)
- **Last completed:** Problem 1.8 Zero Matrix (session 8) — all 12 tests pass, O(1) space via first-row/col markers
- **Completed so far:** 1.1–1.8 (all except 1.9)
- **Next up:** 1.9 String Rotation (s2 in s1+s1) — then Linked Lists.

## Mastered so far
- **Big O (quizzed, Tier 1 complete):** loop complexity, recursive runtimes O(branches^depth), space = recursion depth, tree-depth trap, amortized O(1) ArrayList, existence≠counts.
- **Check Permutation (1.2):** sort-compare O(n log n) or frequency count O(n). Permutation = same multiset.
- **Is Unique (1.1):** brute force O(n²), set O(n), bit vector O(n)/O(1).
- **Palindrome Permutation (1.4):** at most ONE odd count. XOR bit-toggle bonus.
- **One Away (1.5):** two-pointer with one allowed shift. match→both, replace→both, insert/remove→only longer. Zero edits allowed.
- **String Compression (1.6):** consecutive runs (i/j window), per-run = 1+len(str(count)), two-pass with early exit. Both passes must handle final run.
- **URLify (1.3):** edit BACKWARDS for in-place growth. p1 reads true content, p2 writes output. Buffer = trueLength + 2·spaces.
- **Rotate Matrix (1.7):** transpose + reverse rows = 90° CW. Triangle bounds range(r+1,n). In-place O(1). Matrix init: list comp not `*n`.
- **Zero Matrix (1.8):** first row/col = marker scratch space (O(1) space). Zero first row/col LAST. Two independent booleans, never nest. O(m·n) time.

## Revision points (from quiz misses)
- Space complexity = depth of recursion tree, not total calls. Rope-ladder mental model.
- Existence ≠ counts. Always test `("aab", "abb")` → False.
- Hash map over chars = O(1) space (bounded by alphabet), not O(n).
- `c in s2` in a loop is O(n·m), not O(n).
- Full details in `notes/01-big-o.md` + `notes/02-arrays-and-strings.md`.

## Files
- Code: `code/pb1.1`–`pb1.8` (.py, tested): permutations, isunique, palindrome-permutation, one-away, compression, urlify, rotate-matrix, zero-matrix
- Quiz logs: `quiz-log/arrays-and-strings-session-01.md` through `-08.md`
- Flashcards: `flashcards/01-big-o.*`, `flashcards/02-arrays-and-strings.*`

## Next session tips
- Ask the user their context %; if > 60%, finish one problem then start a fresh session (state is safe on disk).
- Quiz style preference stored: technical-interview (no multiple choice). Scaffold hints before questions.
