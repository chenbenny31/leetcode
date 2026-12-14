# LC 437 Path Sum III (Medium) — prefix sums on the root path + backtracking
# count downward paths (parent to child, any start, any end) whose vals sum to target
#
# clarify:
# negative vals -> yes, so no early stop
# path -> goes down only, at least one node
# empty tree -> 0
# sum range -> C++ needs long long for the prefix sum


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: subarray-sum-equals-k on every root-to-node path: a path ending here hits
# target if it starts just below an ancestor whose prefix is prefix - target
# T: O(n), S: O(h)
def path_sum(root, target):
    # prefix sum -> times it occurs on the cur root path; 0 = the empty prefix
    prefix_cnt = {0: 1}

    def dfs(node, prefix):
        if not node:
            return 0
        prefix += node.val
        total = prefix_cnt.get(prefix - target, 0)
        prefix_cnt[prefix] = prefix_cnt.get(prefix, 0) + 1
        total += dfs(node.left, prefix)
        total += dfs(node.right, prefix)
        # backtrack: the dict must hold only the cur root path
        prefix_cnt[prefix] -= 1
        return total

    return dfs(root, 0)


# ==================== follow-up 1 ====================
# brute force first -> from every node DFS down summing, O(n * h)

# T: O(n * h), S: O(h)
def path_sum_brute(root, target):
    # paths that start at node
    def count_from(node, remaining):
        if not node:
            return 0
        total = 0
        if node.val == remaining:
            total = 1
        total += count_from(node.left, remaining - node.val)
        total += count_from(node.right, remaining - node.val)
        return total

    if not root:
        return 0
    total = count_from(root, target)
    total += path_sum_brute(root.left, target)
    total += path_sum_brute(root.right, target)
    return total


# ==================== follow-up 3 ====================
# list root-to-leaf paths (LC 113) -> DFS with remaining + path; copy on a match

# T: O(n * h) for the copies, S: O(h) besides output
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


# ==================== tests ====================


def test(label, root, target, want):
    ok = path_sum(root, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    # 5(3(2), -2(_, 4))
    root = TreeNode(5, TreeNode(3, TreeNode(2)), TreeNode(-2, None, TreeNode(4)))
    test("not-from-root", root, 5, 2)
    test("with-negative", root, 3, 2)
    test("zero-sum", TreeNode(1, TreeNode(-1)), 0, 1)
    test("empty", None, 1, 0)


main()

# follow-up:
# 1. brute force first -> from every node DFS down summing, O(n * h)
# 2. array version (LC 560) -> same prefix-count dict over one pass of the array
# 3. list root-to-leaf paths (LC 113) -> DFS with remaining + path; copy on a match
