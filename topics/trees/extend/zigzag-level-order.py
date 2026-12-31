# problem:
# LC 103 Binary Tree Zigzag Level Order Traversal (Medium)
# return node values level by level, alternating left to right and right to left

# clarify:
# root None -> return []
# first level -> left to right
# children order in the queue -> always left first, only the output is reversed

# design:
# BFS + reverse
# reverse every other level before appending it


from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(width)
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


def test(label, root, want):
    ok = zigzag_level_order(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    test("levels", root, [[1], [3, 2]])
    test("empty", None, [])


main()


# follow-up:
# 1. right view -> take the final node before reversing
# 2. related problem -> trees/must/level-order.py
