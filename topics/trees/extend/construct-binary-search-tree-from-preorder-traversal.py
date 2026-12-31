# problem:
# LC 1008 Construct Binary Search Tree from Preorder Traversal
# Reconstruct a BST from its preorder values

# clarify:
# keys -> distinct

# design:
# recurse with an upper bound, take val < bound


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def bst_from_preorder(preorder):
    pos = 0

    def dfs(bound):
        nonlocal pos
        if pos == len(preorder) or preorder[pos] > bound:
            return None
        root = TreeNode(preorder[pos])
        pos += 1
        root.left = dfs(root.val)
        root.right = dfs(bound)
        return root

    # INT_MAX in C++
    return dfs(float("inf"))


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = bst_from_preorder([2, 1, 3])
    test("tree", r.left.val == 1 and r.right.val == 3, True)
    test("single", bst_from_preorder([9]).val, 9)


main()


# follow-up:
# 1. validate input -> ensure all values were consumed
# 2. related problem -> trees/must/build-tree-pre-in.py
