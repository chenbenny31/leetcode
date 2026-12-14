# LC 124 Binary Tree Maximum Path Sum (Hard) — post-order gain + global best
# a path is any chain of adjacent nodes, each used once, not necessarily through the
# root; return the max path sum
#
# clarify:
# empty tree -> no, the tree is non-empty
# negative vals -> yes; a path has at least one node
# path through root? -> not required
# sum range -> C++ int is enough for LC limits


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: every path bends at one node: try both sides there, extend only one upward
# T: O(n), S: O(h)
def max_path_sum(root):
    # best path bending anywhere so far
    best = root.val

    # best downward chain from node
    def dfs(node):
        nonlocal best
        if not node:
            return 0
        # a negative branch is better dropped
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        best = max(best, node.val + left_gain + right_gain)
        # a parent can extend only one side
        return node.val + max(left_gain, right_gain)

    dfs(root)
    return best


# ==================== follow-up 2 ====================
# return the path -> record the best bend node, then follow the larger gains down

# vals along one best path, end to end. T: O(n), S: O(n)
def max_path(root):
    best = root.val
    bend = root
    # gains[node] = best downward chain sum from node
    gains = {None: 0}

    def dfs(node):
        nonlocal best, bend
        if not node:
            return 0
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        total = node.val + left_gain + right_gain
        if total > best:
            best = total
            bend = node
        gains[node] = node.val + max(left_gain, right_gain)
        return gains[node]

    # vals of the best chain from node, empty when its gain is not positive
    def chain(node):
        out = []
        while node and gains[node] > 0:
            out.append(node.val)
            # the chain stops where the rest adds nothing
            if gains[node.left] >= gains[node.right]:
                node = node.left
            else:
                node = node.right
        return out

    dfs(root)
    path = chain(bend.left)
    path.reverse()
    path.append(bend.val)
    for val in chain(bend.right):
        path.append(val)
    return path


# ==================== tests ====================


def test(label, root, want):
    ok = max_path_sum(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    # -3(4(6, 7), 5)
    below = TreeNode(-3, TreeNode(4, TreeNode(6), TreeNode(7)), TreeNode(5))
    test("bend-below-root", below, 17)
    # 2(-1(4), 3)
    through = TreeNode(2, TreeNode(-1, TreeNode(4)), TreeNode(3))
    test("through-negative", through, 8)
    test("all-negative", TreeNode(-3, TreeNode(-1), TreeNode(-2)), -1)


main()

# follow-up:
# 1. diameter (LC 543) -> same skeleton on edge counts: best l + r, return 1 + max(l, r)
# 2. return the path -> record the best bend node, then follow the larger gains down
