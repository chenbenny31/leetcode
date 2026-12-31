# problem:
# LC 701 Insert into a Binary Search Tree
# Insert a new key and return the root

# clarify:
# key -> absent from original tree

# design:
# descend by value and attach at the first missing child


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(h), S: O(1)
def insert_into_bst(root, val):
    if root is None:
        return TreeNode(val)
    cur = root
    while cur:
        if val < cur.val:
            if not cur.left:
                cur.left = TreeNode(val)
                break
            cur = cur.left
        else:
            if not cur.right:
                cur.right = TreeNode(val)
                break
            cur = cur.right
    return root


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = insert_into_bst(None, 3)
    test("left", insert_into_bst(r, 1).left.val, 1)
    test("right", insert_into_bst(r, 5).right.val, 5)
    test("far-left", insert_into_bst(r, 0).left.left.val, 0)
    test("far-right", insert_into_bst(r, 6).right.right.val, 6)


main()


# follow-up:
# 1. duplicates -> maintain a multiplicity per node
# 2. related problem -> trees/must/validate-bst.py
