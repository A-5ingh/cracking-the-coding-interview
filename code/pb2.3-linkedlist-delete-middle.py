class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def deleteMiddle(node):
    node.value = node.next.value
    node.next = node.next.next


def build(vals):
    head = Node(vals[0])
    c = head
    for v in vals[1:]:
        c.next = Node(v)
        c = c.next
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def find(head, value):
    while head and head.value != value:
        head = head.next
    return head


ll = build([1, 2, 3, 4, 5])
deleteMiddle(find(ll, 3))
print(to_list(ll))  # [1, 2, 4, 5]
