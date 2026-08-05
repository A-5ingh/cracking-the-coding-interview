from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def levelOrder(root: Node):
    line = deque([root])
    result = []
    while line:
        level_size = len(line)
        level = []
        for _ in range(level_size):
            node = line.popleft()
            level.append(node.value)
            if node.left:
                line.append(node.left)
            if node.right:
                line.append(node.right)
        result.append(level)
    return result


if __name__ == "__main__":
    #       A
    #      / \
    #     B   C
    #    /     \
    #   D       E
    tree = Node("A", Node("B", Node("D")), Node("C", right=Node("E")))
    assert levelOrder(tree) == [["A"], ["B", "C"], ["D", "E"]]
    assert levelOrder(Node(1)) == [[1]]
    print("all tests pass")
