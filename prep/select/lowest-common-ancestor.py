"""
p and q are nodes of tree, return their lowest common ancestor

clarify:
    both p and q in tree
    p or q could be ancestor
"""

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# return p or q when meet, otherwise pass up result from sub-call
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:  # cur is LCA
        return root
    if left:  # LCA is in sub-tree
        return left
    else:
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
