# problem:
# LC 285 Inorder Successor in BST
# Return the node after p in BST inorder

# clarify:
# largest key -> None

# design:
# walk down, keep the last node we went left at


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(h), S: O(1)
def inorder_successor(root, p):
    successor = None
    cur = root
    while cur:
        if p.val < cur.val:
            successor = cur
            cur = cur.left
        else:
            cur = cur.right
    return successor


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(2, TreeNode(1))
    test("successor", inorder_successor(r, r.left) is r, True)
    test("last", inorder_successor(r, r) is None, True)


main()


# follow-up:
# 1. predecessor -> track smaller candidates on right turns
# 2. related problem -> trees/must/kth-smallest-bst.py
