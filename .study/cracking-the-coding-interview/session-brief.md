# Session Brief — Cracking the Coding Interview

> Regenerated at the end of each session. This is the ONLY file a new session reads to resume.
> Keep under ~50 lines.

## Where we are
- **Current unit:** Linked Lists (Ch 2, Tier 1) — in progress
- **Last completed:** Problem 2.2 Return Kth to Last (session 2) — 9/9 pass, offset technique + k guards
- **Next up:** 2.3 Delete Middle Node (given only that node), then 2.4–2.8.

## Mastered so far
- **Big O (quizzed, Tier 1 complete):** loop complexity, recursive runtimes O(branches^depth), space = recursion depth, tree-depth trap, amortized O(1) ArrayList, existence≠counts.
- **Chapter 1 complete (all 9):** Check Permutation (sort/count), Is Unique (brute/set/bits), Palindrome Permutation (≤1 odd), One Away (two-pointer 1 shift), String Compression (runs + early exit), URLify (edit backwards), Rotate Matrix (transpose+reverse), Zero Matrix (first row/col markers), String Rotation (s1+s1).
- **Linked Lists (2.1–2.2):** pointer = sticky note; delete = prev.next = curr.next; advance prev only on keep; head deletion special; Remove Dups (buffer + no-buffer); Kth-to-Last via **offset technique** (front k ahead, same speed).
- **Patterns owned:** frequency-count/multiset, bit-vector set, odd-count parity (XOR), two-pointer-with-shift, lookahead run-detection, edit-backwards, transpose+reverse, matrix-as-scratch-space, substring-in-doubled-string, two-pointer-walk-with-prev, offset-technique.

## Revision points (from quiz misses)
- Space complexity = depth of recursion tree, not total calls. Rope-ladder mental model.
- Existence ≠ counts. Always test `("aab", "abb")` → False.
- Hash map over chars = O(1) space (bounded by alphabet), not O(n).
- `c in s2` in a loop is O(n·m), not O(n).
- Full details in `notes/01-big-o.md` + `notes/02-arrays-and-strings.md`.

## Files
- Code: `code/pb1.1`–`pb1.9` (.py, tested): all 9 Chapter 1 problems
- Quiz logs: `quiz-log/arrays-and-strings-session-01.md` through `-09.md`
- Flashcards: `flashcards/01-big-o.*`, `flashcards/02-arrays-and-strings.*`

## Next session tips
- Ask the user their context %; if > 60%, finish one problem then start a fresh session (state is safe on disk).
- Quiz style preference stored: technical-interview (no multiple choice). Scaffold hints before questions.
