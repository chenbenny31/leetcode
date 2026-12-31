# problem:
# LC 572 Subtree of Another Tree
# Check whether a subtree matches all values and shape of a given tree

# clarify:
# matching -> include missing children

# design:
# same-tree check at every node, O(m * n)


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def same_tree(a, b):
    if not a or not b:
        return a is None and b is None
    if a.val != b.val:
        return False
    return same_tree(a.left, b.left) and same_tree(a.right, b.right)


# T: O(mn), S: O(h)
def is_subtree(root, sub_root):
    if same_tree(root, sub_root):
        return True
    if not root:
        return False
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)


def test(label, root, sub_root, want):
    ok = is_subtree(root, sub_root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(2, TreeNode(1))
    test("subtree", r, TreeNode(1), True)
    test("mismatch", r, TreeNode(2), False)


main()


# follow-up:
# 1. many queries -> intern subtree triples by ID
# 2. related problem -> trees/must/diameter-of-binary-tree.py
