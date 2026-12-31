# problem:
# LC 235 Lowest Common Ancestor of a Binary Search Tree (Medium)
# return the lowest common ancestor of nodes p and q in a BST

# clarify:
# p is an ancestor of q -> return p, a node is its own ancestor
# p or q missing from the tree -> assumed both present, this is not checked
# values -> assumed unique

# design:
# walk down by value
# walk down: both smaller go left, both larger go right, else here


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(h), S: O(1)
def lca_bst(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left
        elif p.val > node.val and q.val > node.val:
            node = node.right
        else:
            # p and q split here, or one of them is this node
            return node
    return None


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    test("split", lca_bst(root, root.left, root.right) is root, True)
    test("ancestor", lca_bst(root, root, root.right) is root, True)
    test("left", lca_bst(root, root.left, root.left).val, 1)
    test("right", lca_bst(root, root.right, root.right).val, 3)


main()


# follow-up:
# 1. general tree -> combine left and right child results
# 2. related problem -> trees/must/lca.py
