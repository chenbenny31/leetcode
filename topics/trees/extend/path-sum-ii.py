# problem:
# LC 113 Path Sum II
# List root-to-leaf paths whose values sum to target

# clarify:
# negative values -> allowed

# design:
# DFS with remaining + path; copy on a match


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n*h), S: O(h+output)
def root_to_leaf_paths(root, target):
    res = []
    # vals from the root to the cur node
    path = []

    def dfs(node, remaining):
        if not node:
            return
        path.append(node.val)
        remaining -= node.val
        if not node.left and not node.right and remaining == 0:
            res.append(path[:])
        dfs(node.left, remaining)
        dfs(node.right, remaining)
        path.pop()

    dfs(root, target)
    return res


def test(label, root, target, want):
    ok = root_to_leaf_paths(root, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(-2))
    test("paths", r, -1, [[1, -2]])
    test("no-match", r, 1, [])


main()


# follow-up:
# 1. arbitrary starts -> use prefix frequencies on the current path
# 2. related problem -> trees/must/path-sum-iii.py
