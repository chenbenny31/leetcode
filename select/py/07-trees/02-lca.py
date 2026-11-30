# LC 236 Lowest Common Ancestor of a Binary Tree (Medium) — post-order
# p and q are nodes of the tree; return their lowest common ancestor (a node may be an
# ancestor of itself)
#
# clarify:
# both p and q are in the tree -> LC guarantees it
# p is an ancestor of q -> the answer is p


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: return p or q when met; a node whose left and right both return something
# is the LCA; otherwise pass up whichever side found something
# T: O(n), S: O(h)
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    if left:
        return left
    return right


def test(label, root, p, q, want):
    ok = lowest_common_ancestor(root, p, q) is want
    print(label, "PASS" if ok else "FAIL")


def main():
    n6 = TreeNode(6)
    n2 = TreeNode(2)
    n0 = TreeNode(0)
    n8 = TreeNode(8)
    n5 = TreeNode(5, n6, n2)
    n1 = TreeNode(1, n0, n8)
    root = TreeNode(3, n5, n1)
    test("different-sides", root, n5, n1, root)
    test("same-side", root, n6, n2, n5)
    test("ancestor-is-p", root, n5, n6, n5)
    test("root-and-leaf", root, root, n8, root)
    test("same-node", root, n6, n6, n6)


main()

# follow-up:
# 1. BST (LC 235) -> walk down: both smaller go left, both larger go right, else here
# 2. parent pointers (LC 1650) -> two pointers up; at the root jump to the other node
# 3. p or q may be missing -> count found nodes; return the LCA only if both were found
