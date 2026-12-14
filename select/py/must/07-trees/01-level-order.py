# LC 102 Binary Tree Level Order Traversal (Medium) — BFS by level size
# return the node values level by level, left to right
#
# clarify:
# empty tree -> []

from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: BFS; the queue size at the start of a round is the size of one level
# T: O(n), S: O(width)
def level_order(root):
    if not root:
        return []
    out = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(level)
    return out


# ==================== follow-up 1 ====================
# zigzag (LC 103) -> reverse every other level before appending it

# LC 103: T: O(n), S: O(width)
def zigzag_level_order(root):
    if not root:
        return []
    out = []
    q = deque([root])
    left_to_right = True
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        if not left_to_right:
            level.reverse()
        out.append(level)
        left_to_right = not left_to_right
    return out


# ==================== follow-up 2 ====================
# right side view (LC 199) -> the last value of each level

# LC 199: the last node of each level
def right_side_view(root):
    if not root:
        return []
    out = []
    q = deque([root])
    while q:
        size = len(q)
        for i in range(size):
            node = q.popleft()
            if i == size - 1:
                out.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return out


# ==================== follow-up 5 ====================
# vertical order (LC 314) -> BFS with a col per node; group by col

# LC 314: cols left to right; inside a col top to bottom, then left to right (BFS
# order gives both). T: O(n), S: O(n)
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


# ==================== tests ====================


def test(label, root, want):
    ok = level_order(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", None, [])
    test("one", TreeNode(1), [[1]])
    test("full", TreeNode(1, TreeNode(2), TreeNode(3)), [[1], [2, 3]])
    test("left-chain", TreeNode(1, TreeNode(2, TreeNode(3))), [[1], [2], [3]])
    across = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3, TreeNode(5)))
    test("across-parents", across, [[1], [2, 3], [4, 5]])


main()

# follow-up:
# 1. zigzag (LC 103) -> reverse every other level before appending it
# 2. right side view (LC 199) -> the last value of each level
# 3. bottom-up (LC 107) -> reverse out at the end
# 4. level averages (LC 637) -> sum(level) / len(level)
# 5. vertical order (LC 314) -> BFS with a col per node; group by col
# 6. no queue -> preorder DFS with depth; a new level when depth == len(out)
# 7. min depth (LC 111) -> return the level of the first leaf popped
# 8. max width with gaps (LC 662) -> queue of (node, pos), children 2p and 2p + 1
