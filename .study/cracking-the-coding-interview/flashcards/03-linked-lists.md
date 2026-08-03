# Linked Lists Flashcards

## Q: What's the time to access the kth element of a linked list?
A: O(k) — must walk k nodes. No O(1) index access like an array.

## Q: What operations are O(1) on a linked list that aren't on an array?
A: Insert and delete at the head (given the node, deletion is O(1)).

## Q: What is the Runner Technique?
A: Two pointers moving simultaneously, one ahead of the other. Fast pointer hops 2 for every 1 hop of slow → when fast hits the end, slow is at the midpoint.

## Q: What's the time to delete a node with value d from a singly linked list?
A: O(n) — walk to find it, unlink prev.next = n.next. Special-case the head (return head.next).

## Q: What's a key risk when accessing a list via a bare head reference?
A: If head changes, other references still point to the old head. Wrap in a LinkedList class or return the new head.

## Q: What is the space cost of recursive linked list solutions?
A: O(n) — call stack depth n.

## Q: How does the two-pointer (offset) technique find kth-to-last?
A: Move one pointer k ahead, then advance both — when the front hits null, the back is at kth-to-last.

## Q: How do you delete a middle node given ONLY that node (2.3)?
A: Copy the next node's data into the current node, then unlink the next node (current.next = current.next.next). O(1) but can't delete the last node.

## Q: How do you detect a cycle in a linked list (2.8)?
A: Fast/slow pointers. If they meet, there's a cycle. Then: move one pointer back to head, advance both one step — they meet at the loop's start.

## Q: What does the fast/slow "meeting point → loop start" trick rely on?
A: The distance from head to loop start equals the distance from the meeting point around the loop back to the loop start.
