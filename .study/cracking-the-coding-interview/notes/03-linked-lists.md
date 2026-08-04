# Linked Lists — Notes

## Core ideas
- Sequence of nodes; each points to next (singly) or next+prev (doubly).
- **No O(1) index access** (unlike array) — finding kth element = walk k nodes.
- **O(1) insert/delete at head** — the big win over arrays.
- Access via head reference; changes to head need care (wrap in a LinkedList class or return new head).
- Interview: know if singly or doubly, and whether you may modify the input.

## Node & basic ops (singly)
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
```
- **Delete node with value d:** handle head specially (head.data == d → return head.next), else walk and unlink `prev.next = n.next`.
- **Always check null pointers. Update head/tail when needed.**

## The Runner Technique (core pattern)
- Two pointers moving simultaneously, one ahead of the other.
- Fast ahead by fixed amount, OR fast hops 2 for slow's 1.
- Classic use: fast moves 2, slow moves 1 → **when fast hits end, slow is at midpoint.**
- Also used to detect cycles and find kth-to-last.
- Pattern: **slow/fast pointers**.

## Recursion note
- Recursive LL solutions take **O(n) space** (call stack depth).
- Can always be done iteratively (may be more complex).

## Chapter 2 problems at a glance
| # | Problem | Key technique | Runtime |
|---|---|---|---|
| 2.1 | Remove Dups | hash set; no-buffer → two pointers | O(n) / O(n²) |
| 2.2 | Return Kth to Last | two pointers, offset k | O(n) |
| 2.3 | Delete Middle Node | copy next into current, skip after | O(1) |
| 2.4 | Partition | two lists (less/greater), merge | O(n) |
| 2.5 | Sum Lists | digit-by-digit + carry | O(n) |
| 2.6 | Palindrome | reverse half / runner + stack | O(n) |
| 2.7 | Intersection | align by length, walk together | O(n) |
| 2.8 | Loop Detection | fast/slow, then meeting point → loop start | O(n) |

## POINTER MECHANICS (must internalize — learner struggled here)
- A linked list "index" = **moving a pointer (sticky note)**, not jumping. `curr = curr.next` moves the note one box.
- A node only knows what's AFTER it. **No backward** — can't delete a node from itself in a singly list.
- Delete = `prev.next = curr.next` (sew around the node). Hold TWO pointers: prev + curr.
- Walk rhythm: on KEEP advance both; on DELETE advance only curr (prev stays — next node might also be dup).
- Head deletion is special: `return head.next`.
- Visual: "grab the arrow of the box before the one being deleted, re-point it past."

## REVISION REFERENCE — Remove Dups (2.1)
- **With buffer:** `seen` set + prev/curr, prev advances only on kept. O(n)/O(n).
- **No buffer:** nested walk — outer picks value, inner removes matches. O(n²)/O(1).
- Both match book. Pattern: **two-pointer walk with prev**.

## REVISION REFERENCE — Return Kth to Last (2.2)
- **Offset technique** (NOT runner): two pointers SAME speed, front starts k ahead. Fixed gap = k → when front hits null, back is kth-to-last. Works any length, no size needed.
- Runner (2x) finds the MIDPOINT; offset (k ahead) finds kth-from-end — don't conflate.
- Check headstart completion AFTER the loop (`if k != 0: return None`), NOT inside on `kth.next` (that breaks valid k==length, since last node's next is legitimately null).
- Convention: k=1 = last → `if k <= 0: return None` covers 0 and negatives. Confirm 0-vs-1-indexed k with interviewer.
- O(n) time, O(1) space.

## REVISION REFERENCE — Delete Middle Node (2.3)
- Given ONLY the node (no head, no prev) → **node-absorption:** copy `node.next.value` into node, unlink next (`node.next = node.next.next`). O(1).
- Fails on TAIL (no next to steal; no prev). Problem excludes first+last.
- Pattern: "become the next node."

## REVISION REFERENCE — Partition (2.4)
- **Loose partition:** all < x before all ≥ x. Order within sides free. 5 is NOT a pivot boundary.
- **Head stays, tail walks:** two lists, each needs head + tail (4 pointers). First append sets head=tail; later `tail.next=p; tail=p`.
- **Edge case:** if one side empty → return the other.
- **Complexity check (learner stated correctly):** O(n) time, O(n) space (copies nodes).
- Two-list stable = O(n) time, O(n) space. Book reuses nodes (`next=node.next; node.next=null`) → O(1) space. Unstable head/tail-growing variant also O(1).
- **Naming lesson (book comparison):** `tail`/`tail2` are ambiguous → book's `beforeEnd`/`afterEnd`/`beforeStart`/`afterStart` are self-documenting. The one cleanup worth taking.
- Pattern: **split into two lists by a predicate, then merge.**
