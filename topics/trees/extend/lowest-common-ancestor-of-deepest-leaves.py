# problem:
# LC 1123 Lowest Common Ancestor of Deepest Leaves
# Find the lowest common ancestor of all deepest leaves

# clarify:
# one deepest leaf -> return that leaf

# design:
# postorder keeps the deeper answer or the current node on equal depths


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(h)
def lca_deepest_leaves(root):

    def dfs(node):
        if not node:
            return 0, None
        a, left = dfs(node.left)
        b, right = dfs(node.right)
        if a > b:
            return a + 1, left
        if b > a:
            return b + 1, right
        return a + 1, node
    return dfs(root)[1]


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2), TreeNode(3))
    test("split", lca_deepest_leaves(r) is r, True)
    r.left.left = TreeNode(4)
    test("deeper", lca_deepest_leaves(r) is r.left.left, True)
    test("single", lca_deepest_leaves(TreeNode(1, None, TreeNode(2))).val, 2)


main()


# follow-up:
# 1. weighted edges -> add each child edge weight before comparing
# 2. related problem -> trees/must/lca.py
