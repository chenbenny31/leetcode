# problem:
# LC 298 Binary Tree Longest Consecutive Sequence
# Find the longest downward path increasing by exactly one at each edge

# clarify:
# length -> count nodes

# design:
# run = parent run + 1 if val = parent + 1, else 1


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# len in nodes, parent to child only
# T: O(n), S: O(h)
def longest_consecutive(root):
    best = 0

    def dfs(node, parent_val, run):
        nonlocal best
        if not node:
            return
        if node.val == parent_val + 1:
            run += 1
        else:
            run = 1
        best = max(best, run)
        dfs(node.left, node.val, run)
        dfs(node.right, node.val, run)

    if root:
        dfs(root, root.val, 0)
    return best


def test(label, root, want):
    ok = longest_consecutive(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(2, TreeNode(3))
    test("chain", r, 2)
    test("empty", None, 0)


main()


# follow-up:
# 1. allow turns -> combine increasing and decreasing arms
# 2. related problem -> trees/must/diameter-of-binary-tree.py
