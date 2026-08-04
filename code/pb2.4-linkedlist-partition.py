class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def partitionX(head, x):
    less, more, tail, tail2 = None, None, None, None
    while head:
        val = head.value
        p = Node(val)
        if val < x:
            if less:
                tail.next = p
                tail = p
            else:
                less = tail = p
        else:
            if more:
                tail2.next = p
                tail2 = p
            else:
                more = tail2 = p
        head = head.next
    if tail is None:
        return more
    tail.next = more
    return less


def build(vals):
    h = Node(vals[0])
    c = h
    for v in vals[1:]:
        c.next = Node(v)
        c = c.next
    return h


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


print(to_list(partitionX(build([3, 5, 8, 5, 10, 2, 1]), 5)))  # [3, 2, 1, 5, 8, 5, 10]
print(to_list(partitionX(build([5, 5, 5]), 3)))                # [5, 5, 5]
print(to_list(partitionX(build([10, 1, 9, 2, 8]), 5)))         # [1, 2, 10, 9, 8]
