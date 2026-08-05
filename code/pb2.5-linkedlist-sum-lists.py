class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def sumLists(a, b):
    l = tail = None
    carry = 0
    while a or b:
        first = a.value if a else 0
        second = b.value if b else 0
        total = carry + first + second
        digit = total % 10
        carry = total // 10

        node = Node(digit)
        if tail:
            tail.next = node
        else:
            l = node
        tail = node

        a = a.next if a else None
        b = b.next if b else None

    if carry > 0:
        tail.next = Node(carry)
    return l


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


print(to_list(sumLists(build([7, 1, 6]), build([5, 9, 2]))))  # [2, 1, 9]  (617+295=912)
print(to_list(sumLists(build([7, 1]), build([5, 9, 2]))))     # [2, 1, 3]  (17+295=312)
print(to_list(sumLists(build([9, 9]), build([1]))))            # [0, 0, 1]  (99+1=100)
