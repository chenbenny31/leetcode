# LC 987 Vertical Order Traversal (Hard) — collect (col, row, val), sort, group
# root at (row 0, col 0); left child (row + 1, col - 1), right child (row + 1, col + 1);
# return the columns left to right, each top to bottom
#
# clarify:
# same row and col -> smaller val first
# dup vals -> each node is listed
# empty tree -> []

from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: sorting (col, row, val) tuples gives exactly the required order
# T: O(n log n), S: O(n)
def vertical_traversal(root):
    # (col, row, val) of every node
    cells = []

    def dfs(node, row, col):
        if not node:
            return
        cells.append((col, row, node.val))
        dfs(node.left, row + 1, col - 1)
        dfs(node.right, row + 1, col + 1)

    dfs(root, 0, 0)
    cells.sort()

    result = []
    prev_col = 0
    for i in range(len(cells)):
        col, row, val = cells[i]
        # a new column starts a new group
        if i == 0 or col != prev_col:
            result.append([])
        result[-1].append(val)
        prev_col = col
    return result


# ==================== follow-up 1 ====================
# LC 314 (same row -> left to right, no val sort) -> BFS with col, keep visit order

# T: O(n), S: O(n)
def vertical_order(root):
    if not root:
        return []
    # columns[col] = vals in BFS order; the root is col 0
    columns = defaultdict(list)
    q = deque([(root, 0)])
    lo = 0
    hi = 0
    while q:
        node, col = q.popleft()
        columns[col].append(node.val)
        lo = min(lo, col)
        hi = max(hi, col)
        if node.left:
            q.append((node.left, col - 1))
        if node.right:
            q.append((node.right, col + 1))
    result = []
    for col in range(lo, hi + 1):
        result.append(columns[col])
    return result


# ==================== follow-up 2 ====================
# avoid the full sort -> dict col -> [(row, val)], sort each column only

# T: O(n log m), m = largest column; S: O(n)
def vertical_traversal_by_col(root):
    columns = defaultdict(list)
    lo = 0
    hi = 0

    def dfs(node, row, col):
        nonlocal lo, hi
        if not node:
            return
        columns[col].append((row, node.val))
        lo = min(lo, col)
        hi = max(hi, col)
        dfs(node.left, row + 1, col - 1)
        dfs(node.right, row + 1, col + 1)

    if not root:
        return []
    dfs(root, 0, 0)
    result = []
    for col in range(lo, hi + 1):
        cells = columns[col]
        cells.sort()
        vals = []
        for row, val in cells:
            vals.append(val)
        result.append(vals)
    return result


# ==================== tests ====================


def test(label, root, want):
    ok = vertical_traversal(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    # 1(2(4, 6), 3(5, 7)): 6 and 5 share row 2, column 0
    left = TreeNode(2, TreeNode(4), TreeNode(6))
    right = TreeNode(3, TreeNode(5), TreeNode(7))
    test("tie-by-value", TreeNode(1, left, right), [[4], [2], [1, 5, 6], [3], [7]])
    test("single", TreeNode(9), [[9]])
    test("empty", None, [])


main()

# follow-up:
# 1. LC 314 (same row -> left to right, no val sort) -> BFS with col, keep visit order
# 2. avoid the full sort -> dict col -> [(row, val)], sort each column only
