class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def kthToLast(head, k):
    if k <= 0:
        return None
    curr, kth = head, head
    while k != 0 and kth:
        kth = kth.next
        k -= 1
    if k != 0:
        return None
    while kth:
        kth = kth.next
        curr = curr.next
    return curr.value


def build(vals):
    head = Node(vals[0])
    c = head
    for v in vals[1:]:
        c.next = Node(v)
        c = c.next
    return head


ll = build([1, 2, 3, 4, 5])
print(kthToLast(ll, 0))  # None (invalid k under k=1-is-last)
print(kthToLast(ll, 1))  # 5
print(kthToLast(ll, 2))  # 4
print(kthToLast(ll, 5))  # 1
print(kthToLast(ll, 6))  # None (k too big)
