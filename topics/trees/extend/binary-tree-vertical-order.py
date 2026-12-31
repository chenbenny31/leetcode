# problem:
# LC 314 Binary Tree Vertical Order Traversal (Medium)
# list node values column by column, left to right; top to bottom within a column,
# left to right on the same row

# clarify:
# root None -> return []
# same row and column -> left one first, the BFS push order
# dup values -> kept, every node is listed
# output shape -> one vector per column, no empty columns

# design:
# BFS with column numbers
# BFS with a col per node; group by col


from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 314: cols left to right; inside a col top to bottom, then left to right (BFS
# order gives both)
# T: O(n), S: O(n)
def vertical_order(root):
    if not root:
        return []
    # columns[c] = values in col c; the root is col 0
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
    out = []
    for col in range(lo, hi + 1):
        out.append(columns[col])
    return out


def test(label, root, want):
    ok = vertical_order(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    root.left.right = TreeNode(4)
    test("columns", root, [[2], [1, 4], [3]])
    test("empty", None, [])


main()


# follow-up:
# 1. ties by value -> sort by column, row and value
# 2. related problem -> trees/must/level-order.py
