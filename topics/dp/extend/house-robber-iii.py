# problem:
# LC 337 House Robber III (Medium)
# houses form a binary tree; two directly linked houses cannot both be robbed. Return
# the maximum cash

# clarify:
# root None -> 0
# linked -> parent and child only, grandparent and grandchild may both be robbed
# values -> non-negative (LC)
# skewed tree -> recursion depth = n

# design:
# tree DP, take / skip
# each node returns (best if robbed, best if skipped)


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 337: never rob a node and its child; each node returns (best if robbed, best if
# skipped) for its subtree
# T: O(n), S: O(h)
def rob_tree(root):
    def dfs(node):
        if node is None:
            return (0, 0)
        left_take, left_skip = dfs(node.left)
        right_take, right_skip = dfs(node.right)
        take = node.val + left_skip + right_skip
        skip = max(left_take, left_skip) + max(right_take, right_skip)
        return (take, skip)

    return max(dfs(root))


def test(label, root, want):
    ok = rob_tree(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(4, TreeNode(3), TreeNode(2))
    test("children", root, 5)
    test("empty", None, 0)


main()


# follow-up:
# 1. linear street -> roll two previous DP values
# 2. related problem -> dp/must/house-robber.py
