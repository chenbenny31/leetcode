# problem:
# LC 1650 Lowest Common Ancestor of a Binary Tree III
# Find the lowest shared ancestor using only parent pointers

# clarify:
# root parent -> None

# design:
# two pointers up; at the root jump to the other node


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.parent = None
        self.left = left
        self.right = right


# LC 1650: every node has .parent (None at the root), and the root is not given.
# a walks p -> root then q -> ...; b walks q -> root then p -> ... Both walk
# depth(p) + depth(q) steps, so they meet at the LCA
# T: O(h), S: O(1)
def lca_parent(p, q):
    a = p
    b = q
    while a is not b:
        if a.parent:
            a = a.parent
        else:
            a = q
        if b.parent:
            b = b.parent
        else:
            b = p
    return a


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(1)
    c = TreeNode(2)
    c.parent = r
    test("ancestor", lca_parent(c, r) is r, True)
    test("same", lca_parent(r, r) is r, True)


main()


# follow-up:
# 1. many queries -> preprocess binary lifting ancestors
# 2. related problem -> trees/must/lca.py
