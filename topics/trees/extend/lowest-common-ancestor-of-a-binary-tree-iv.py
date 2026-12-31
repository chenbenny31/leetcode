# problem:
# LC 1676 Lowest Common Ancestor of a Binary Tree IV
# Find the lowest common ancestor of multiple target nodes

# clarify:
# targets -> distinct and present

# design:
# return a target when encountered and combine nonempty child results


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 1676: LCA of all the nodes in targets, all in the tree
# T: O(n), S: O(h+k)
def lca_many(root, targets):
    wanted = set(targets)

    def dfs(node):
        if node is None or node in wanted:
            return node
        left = dfs(node.left)
        right = dfs(node.right)
        if left and right:
            return node
        if left:
            return left
        return right

    return dfs(root)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2), TreeNode(3))
    test("both", lca_many(r, [r.left, r.right]) is r, True)
    test("single", lca_many(r, [r.left]) is r.left, True)
    test("right", lca_many(r, [r.right]) is r.right, True)


main()


# follow-up:
# 1. missing targets -> aggregate found counts
# 2. related problem -> trees/must/lca.py
