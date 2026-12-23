# problem:
# LC 226 Invert Binary Tree (Easy)
# mirror a binary tree by swapping every node's children

# clarify:
# root None -> return None
# in place or a copy -> in place, the same root is returned
# one child only -> it moves to the other side

# design:
# iterative DFS
# visit each node once and swap children in place


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def invert_tree(root):
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            node.left, node.right = node.right, node.left
            stack.extend([node.left, node.right])
    return root


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2))
    test("swap", invert_tree(root).right.val, 2)
    test("empty", invert_tree(None) is None, True)


main()


# follow-up:
# 1. immutable tree -> construct mirrored copies
# 2. symmetry -> compare left and right in mirror order
