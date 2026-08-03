# Quiz Log — Linked Lists Session 3

**Date:** 2026-08-03
**Unit:** linked-lists
**Format:** technical-interview (code written by learner, executed before judging)

## Problem 2.3 — Delete Middle Node

Delete a node (not first/last) given ONLY access to that node — no head, no prev.

### Learner's solution (first try)
```python
def deleteMiddle(node):
    node.value = node.next.value   # steal next's value
    node.next = node.next.next     # unlink next
```
- Result: ALL PASS (delete 3rd, 2nd, and 3rd-of-4 nodes).
- O(1) time, O(1) space.
- Learner correctly identified: can't delete the TAIL (node.next is null, nothing to copy; no prev to reach back). Problem excludes first+last.

### Why the trick works
- Can't remove THIS node (no prev) → make it BECOME the next node (copy value), then unlink the next. The "deleted" node now carries the next node's data; the next node is gone.

### Book comparison
- Identical solution.

### Interview presentation
- State: "I can't delete this node, so I make it become the next node, then unlink that one. That's why the tail can't be handled — no next node to steal from."

## Key takeaways recorded for revision
- Delete-given-node trick: copy next into current, unlink next. O(1).
- Fails on tail (nothing to copy). Pattern: **node-absorption / "become the next node."**
