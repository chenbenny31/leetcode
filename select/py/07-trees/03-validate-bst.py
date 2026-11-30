# LC 98 Validate Binary Search Tree (Medium) — DFS with (lo, hi) bounds
# true if every node is greater than all values in its left subtree and less than all
# values in its right subtree
#
# clarify:
# duplicates -> invalid (strict)
# empty tree -> true
# bound -> the whole subtree, not only the children


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# does every node of the subtree lie strictly inside (lo, hi)
def within(node, lo, hi):
    if node is None:
        return True
    if node.val <= lo or node.val >= hi:
        return False
    return within(node.left, lo, node.val) and within(node.right, node.val, hi)


# core idea: each node must lie strictly inside the bounds its ancestors set
# T: O(n), S: O(h)
def is_valid_bst(root):
    return within(root, float("-inf"), float("inf"))


def test(label, root, want):
    ok = is_valid_bst(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", None, True)
    test("one", TreeNode(1), True)
    test("valid", TreeNode(2, TreeNode(1), TreeNode(3)), True)
    test("left-too-big", TreeNode(2, TreeNode(3)), False)
    test("duplicate", TreeNode(2, TreeNode(2)), False)
    right = TreeNode(6, TreeNode(3), TreeNode(7))
    test("deep-violation", TreeNode(5, TreeNode(4), right), False)
    test("deep-valid", TreeNode(5, TreeNode(3, None, TreeNode(4)), TreeNode(7)), True)


main()

# follow-up:
# 1. inorder -> an iterative inorder walk must be strictly increasing; compare with prev
# 2. kth smallest (LC 230) -> inorder, stop at the k-th node
# 3. two nodes swapped (LC 99) -> inorder, find the two drops, swap their values
