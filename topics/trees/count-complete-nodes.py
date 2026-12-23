# problem:
# LC 222 Count Complete Tree Nodes (Easy)
# count the nodes of a complete binary tree in less than O(n) time

# clarify:
# root None -> return 0
# tree shape -> assumed complete, the perfect-subtree test relies on it

# design:
# skip perfect subtrees
# equal leftmost and rightmost depths mean perfect, 2^h - 1; else recurse


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(log^2 n), S: O(log n)
def count_nodes(root):

    def dfs(node):
        left = node
        right = node
        height = 0
        while right:
            height += 1
            left = left.left
            right = right.right
        if not left:
            return (1 << height) - 1
        return 1 + dfs(node.left) + dfs(node.right)
    return dfs(root)


def test(label, root, want):
    ok = count_nodes(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("tree", TreeNode(1, TreeNode(2)), 2)
    test("empty", None, 0)


main()


# follow-up:
# 1. arbitrary tree -> count visits in DFS
# 2. last level only -> binary search occupied positions
