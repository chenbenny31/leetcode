# 24 · Zigzag Level Order (ByteDance big-model infra round 1, xhs [19]) — LC 103
# Return node values level by level: level 0 left to right, level 1 right to left,
# then alternate.
#
# clarify:
# empty tree -> []
# core idea: plain BFS by level; reverse every other level before appending.

from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n) for the queue
def zigzag_level_order(root):
    if root is None:
        return []
    out = []
    queue = deque([root])
    left_to_right = True
    while queue:
        level = []
        # the queue holds exactly this level right now
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        if not left_to_right:
            level.reverse()
        out.append(level)
        left_to_right = not left_to_right
    return out


def test(label, root, want):
    print(label, "PASS" if zigzag_level_order(root) == want else "FAIL")


def main():
    test("empty", None, [])
    test("one-node", TreeNode(1), [[1]])
    #       1
    #     /   \
    #    2     3
    #   / \     \
    #  4   5     6
    left = TreeNode(2, TreeNode(4), TreeNode(5))
    right = TreeNode(3, None, TreeNode(6))
    root = TreeNode(1, left, right)
    test("three-levels", root, [[1], [3, 2], [4, 5, 6]])


main()

# follow-up:
# 1. no reverse -> deque per level: appendleft on right-to-left levels
# 2. two stacks -> pop from one, push children into the other, swap push order each level
# 3. vertical order (LC 987) -> BFS with (row, col), group by col, sort ties by value
