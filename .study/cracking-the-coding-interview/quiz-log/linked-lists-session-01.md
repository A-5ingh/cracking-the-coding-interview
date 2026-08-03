# Quiz Log — Linked Lists Session 1

**Date:** 2026-08-03
**Unit:** linked-lists
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 2.1 — Remove Dups (with and without buffer)

### Foundation teaching
- Learner struggled with linked-list pointer mechanics (thinking in arrays).
- Taught with visuals: pointer = sticky note; `curr = curr.next` moves the note; a node only knows what's AFTER it (no backward); deletion = `prev.next = curr.next` (sew around).
- Key insight: you can't delete a node from itself in a singly list — need the node behind it.
- Learner traced `1→2→1` and `1→1→2` mentally; correctly predicted `prev.next` (2) → `curr.next` (4) removes 3.

### With buffer
- `seen` set + `prev`/`curr`, prev advances only on kept nodes.
- Result: 6/6 pass. O(n) time, O(n) space.
- Book-identical (HashSet + previous pointer).

### No buffer (follow-up)
- Learner first suggested sorting — probed: sorting changes relative order and uses extra space; the intended fallback is nested-walk brute force (O(n²), O(1)).
- Attempt 1: outer/inner loops — BUG: duplicate branch wrote `outer.next = inner.next` (wrong node — not behind the dup) AND didn't advance `inner` → infinite loop. Learner self-diagnosed the loop before I executed.
- Probing: inner = curr; the unused `prev` is the node behind inner.
- Attempt 2 (final): `prev.next = inner.next` + advance inner in both branches.
- Result: **7/7 pass** (incl. consecutive dups, all-dups, no-dups).
- O(n²) time, O(1) space — matches book's runner approach.

### Book comparison
- With buffer: identical (HashSet + previous).
- No buffer: book uses `runner`/`runner.next`; learner uses `prev`/`inner`. Same structure.

## Key takeaways recorded for revision
- Linked list "index" = moving a pointer (sticky note), not jumping.
- Can't delete a node from itself (singly) — hold prev.
- Delete: `prev.next = curr.next`; advance prev only on KEEP, always advance curr.
- No-buffer dup removal = nested walk O(n²)/O(1).
