# Quiz Log — Linked Lists Session 4

**Date:** 2026-08-04
**Unit:** linked-lists
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 2.4 — Partition

Partition a linked list around x: all nodes < x before all nodes ≥ x (loose partition, not pivot-sort).

### Concept clarity
- Learner was confused by the sample output (10 before 5). Taught: the rule is ONLY "every < x value is left of every ≥ x value." Within each side, order is free. 10 ≥ 5, so it belongs on the right side — output `[3,1,2] [10,5,5,8]` is valid.
- The only invalid output: a < x node appearing after a ≥ x node.

### Attempt 1 (learner): two lists, but broken append
- Used `less.next = p` every time → rewires the HEAD's next, clobbering earlier appends. Traced `3→2→1`: after third append, head's next = [1], the [2] node is orphaned. Also `p = p.next` was a no-op on a fresh Node.
- Teaching: `less` must stay at head (to return it); need a separate `tail` that advances. This is the "head stays, tail walks" pattern.

### Attempt 2 (learner): head + tail for both lists
- `less, more, tail, tail2`. First append sets head=tail=p; later appends tail.next=p; tail=p.
- Passed 3/3 first cases, then crashed on `[5,5,5]` x=3: all nodes ≥ x → `less`/`tail` are None → `tail.next` AttributeError.

### Attempt 3 (learner): `if tail is None: return more`
- Result: **ALL 9 PASS** (incl. all-≥, single, mixed, equal-value cases).
- O(n) time, O(n) space (copies nodes).

### Book comparison
- Book's solution: IDENTICAL structure (beforeStart/beforeEnd/afterStart/afterEnd, split on < x, merge beforeEnd.next=afterStart, beforeStart==null→afterStart). Book reuses existing nodes (node.next=null then relink) → O(1) extra space vs learner's O(n) copies. Both accepted.
- Book variant 2: grow at head/tail with existing nodes → O(1) space in-place, unstable.

## Key takeaways recorded for revision
- Partition = loose: all < x before all ≥ x; order within sides free.
- **Head stays, tail walks** — the append pattern for building lists (4 pointers: head+tail × 2 lists).
- Edge case: if one side is empty, return the other side.
- Stable two-list = O(n) time, O(n) space; book's node-reuse = O(1) space.
- Learner's frustration: logic clear, mechanics hard — this is the pointer-bookkeeping skill this chapter trains; reps are working.
