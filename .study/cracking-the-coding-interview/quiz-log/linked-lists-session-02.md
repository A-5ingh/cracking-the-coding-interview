# Quiz Log — Linked Lists Session 2

**Date:** 2026-08-03
**Unit:** linked-lists
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 2.2 — Return Kth to Last

Find the kth-to-last element of a singly linked list.

### Concept teaching
- Learner conflated the two-pointer variants: Runner (fast/slow 2x → MIDPOINT) vs **Offset** (same speed, front starts k ahead → kth-to-last). Untangled visually.
- Key property: same-speed pointers keep a FIXED gap of k → when front falls off the end, back is k from the end. No length needed, works for odd/even.

### Attempt 1 (learner): offset technique, first shot
- headstart loop (front k ahead) + lockstep loop. Result: 4/5.
- Failure: k=6 on 5 nodes → returned head value (1). Headstart ran off the end while k never hit 0; guard didn't catch it.

### Attempt 2 (learner): guard INSIDE headstart (`if not kth.next: return None`)
- Broke k=5 (first element) — at the last valid headstart step, kth.next is legitimately null, so it returned None prematurely. Learner correctly diagnosed "it breaks 1st element."
- Lesson: the check belongs AFTER the loop, on k, not on kth.next inside it.

### Attempt 3 (learner): check `if k != 0` AFTER headstart
- Result: 7/7 (incl. k=6, k=7 → None). Correct fix: if k didn't drain to 0, kth ran off the list first.

### Attempt 4 (learner asked about k=0)
- k=0 → headstart loop never runs (k already 0), `if k != 0` guard skips, lockstep walks curr to null → crash on `.value`.
- Book's structure avoids it implicitly (for-loop headstart + gap-0 pointers ride to null together), but learner's explicit `if k <= 0: return None` is clearer — states the k=1-is-last convention.
- Result: **ALL 9 PASS** (k=0, negatives, k=too-big all → None).

### Book comparison
- Book: for-loop headstart with in-loop null check, then lockstep. Same O(n)/O(1). Learner's explicit guard is arguably better interview practice (naming the convention).
- Convention note: always confirm 0- vs 1-indexed k with interviewer.

## Key takeaways recorded for revision
- **Offset technique** (not runner): same speed, front k ahead → kth-to-last. Fixed gap = k.
- Check headstart completion AFTER the loop on k, not inside on kth.next (breaks valid k==length).
- k=1-is-last → `if k <= 0: return None` (handles 0 and negatives).
- Confirm k convention in interviews.
