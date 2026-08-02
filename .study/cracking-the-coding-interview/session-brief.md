# Session Brief — Cracking the Coding Interview

> Regenerated at the end of each session. This is the ONLY file a new session reads to resume.
> Keep under ~50 lines.

## Where we are
- **Current unit:** Arrays & Strings (Tier 1, in progress)
- **Last completed:** Problem 1.1 Is Unique (session 2), Problem 1.2 Check Permutation (session 1)
- **Next up:** Problem 1.4 Palindrome Permutation (reuses counting technique) or 1.5 One Away (two pointers), then finish the remaining Arrays & Strings problems before moving to Linked Lists.

## Mastered so far
- **Big O (quizzed, Tier 1 complete):** loop complexity (sequential/nested/two-input), recursive runtimes O(branches^depth), space = recursion depth not call count, tree-depth trap (balanced→O(log N) depth), amortized O(1) ArrayList, existence≠counts.
- **Check Permutation (1.2):** two correct solutions — sort-compare O(n log n), frequency count O(n). Lesson: permutation = same multiset (letters AND counts).
- **Is Unique (1.1):** three solutions — brute force O(n²), set O(n)/O(1), bit vector O(n)/O(1). Bit-vector mental model understood (bit = switch, & checks, | sets, 1<<k = bit k).

## Revision points (from quiz misses)
- Space complexity = depth of recursion tree, not total calls. Rope-ladder mental model.
- Existence ≠ counts. Always test `("aab", "abb")` → False.
- Hash map over chars = O(1) space (bounded by alphabet), not O(n).
- `c in s2` in a loop is O(n·m), not O(n).
- Full details in `notes/01-big-o.md` + `notes/02-arrays-and-strings.md`.

## Files
- Code: `code/pb1-string-permutations.py`, `code/pb2-string-isunique.py` (all solutions, tested)
- Quiz logs: `quiz-log/arrays-and-strings-session-01.md`, `-session-02.md`
- Flashcards: `flashcards/01-big-o.*`, `flashcards/02-arrays-and-strings.*`

## Next session tips
- Ask the user their context %; if > 60%, finish one problem then start a fresh session (state is safe on disk).
- Quiz style preference stored: technical-interview (no multiple choice). Scaffold hints before questions.
