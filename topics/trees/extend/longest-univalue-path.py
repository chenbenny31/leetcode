# problem:
# LC 687 Longest Univalue Path (Medium)
# return the len in edges of the longest path whose nodes all have the same value

# clarify:
# path through the root -> not required
# root None or single node -> 0
# unit -> edges, not nodes

# design:
# post-order arms
# arm = child arm + 1 if child val == val, else 0


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# len in edges
# T: O(n), S: O(h)
def longest_univalue_path(root):
    best = 0

    # edges of the longest same-val chain going down from node
    def dfs(node):
        nonlocal best
        if not node:
            return 0
        left_down = dfs(node.left)
        right_down = dfs(node.right)
        left_arm = 0
        right_arm = 0
        if node.left and node.left.val == node.val:
            left_arm = left_down + 1
        if node.right and node.right.val == node.val:
            right_arm = right_down + 1
        best = max(best, left_arm + right_arm)
        return max(left_arm, right_arm)

    dfs(root)
    return best


def test(label, root, want):
    ok = longest_univalue_path(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(2, TreeNode(2), TreeNode(2))
    test("chain", root, 2)
    test("empty", None, 0)


main()


# follow-up:
# 1. any values -> use ordinary binary-tree diameter
# 2. related problem -> trees/must/diameter-of-binary-tree.py
