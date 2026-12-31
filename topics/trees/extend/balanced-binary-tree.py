# problem:
# LC 110 Balanced Binary Tree
# Check if every node has child heights differing by at most one

# clarify:
# empty -> balanced

# design:
# dfs returns height, or -1 = unbalanced, passed straight up


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def is_balanced(root):
    def dfs(node):
        if not node:
            return 0
        left_height = dfs(node.left)
        if left_height == -1:
            return -1
        right_height = dfs(node.right)
        if right_height == -1:
            return -1
        if abs(left_height - right_height) > 1:
            return -1
        return 1 + max(left_height, right_height)

    return dfs(root) != -1


def test(label, root, want):
    ok = is_balanced(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", None, True)
    test("balanced", TreeNode(1, TreeNode(2), TreeNode(3)), True)
    test("left-chain", TreeNode(1, TreeNode(2, TreeNode(3))), False)
    r = TreeNode(0, None, TreeNode(1, None, TreeNode(2)))
    test("unbalanced-left", TreeNode(3, r), False)
    test("unbalanced-right", TreeNode(3, None, r), False)


main()


# follow-up:
# 1. return offending node -> propagate the first failed check
# 2. related problem -> trees/must/diameter-of-binary-tree.py
