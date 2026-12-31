# problem:
# LC 333 Largest BST Subtree
# Return the largest node count of any subtree satisfying strict BST order

# clarify:
# subtree -> includes all descendants

# design:
# postorder returns bounds and size, invalid ranges block the parent


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def largest_bst_subtree(root):
    best = 0
    inf = float("inf")

    def dfs(node):
        nonlocal best
        if not node:
            return inf, -inf, 0
        a, b, left = dfs(node.left)
        c, d, right = dfs(node.right)
        if b < node.val < c:
            size = left + right + 1
            best = max(best, size)
            return min(a, node.val), max(d, node.val), size
        return -inf, inf, 0
    dfs(root)
    return best


def test(label, root, want):
    ok = largest_bst_subtree(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(2, TreeNode(3), TreeNode(4))
    test("tree", r, 1)
    test("empty", None, 0)


main()


# follow-up:
# 1. return root -> remember the node on each size improvement
# 2. related problem -> trees/must/validate-bst.py
