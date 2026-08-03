class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def removeDups(head):
    seen = set()
    prev, curr = None, head
    while curr:
        if curr.value in seen:
            prev.next = curr.next
        else:
            seen.add(curr.value)
            prev = curr
        curr = curr.next
    return head


def removeDupsNoBuffer(head):
    outer = head
    while outer:
        inner = outer.next
        prev = outer
        while inner:
            if outer.value == inner.value:
                prev.next = inner.next
            else:
                prev = inner
            inner = inner.next
        outer = outer.next
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def build(values):
    head = Node(values[0])
    curr = head
    for v in values[1:]:
        curr.next = Node(v)
        curr = curr.next
    return head


print(to_list(removeDups(build([1, 2, 1, 3, 2]))))         # [1, 2, 3]
print(to_list(removeDupsNoBuffer(build([1, 2, 1, 3, 2])))) # [1, 2, 3]
print(to_list(removeDupsNoBuffer(build([1, 1, 1]))))       # [1]
