# problem:
# LC 107 Binary Tree Level Order Traversal II
# Return node values by level from bottom to top

# clarify:
# within level -> left to right

# design:
# run level-order BFS and reverse the list of levels


from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n)
def level_order_bottom(root):
    if not root:
        return []
    queue = deque([root])
    res = []
    while queue:
        row = []
        for _ in range(len(queue)):
            cur = queue.popleft()
            row.append(cur.val)
            if cur.left:
                queue.append(cur.left)
            if cur.right:
                queue.append(cur.right)
        res.append(row)
    res.reverse()
    return res


def test(label, root, want):
    ok = level_order_bottom(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2))
    test("levels", r, [[2], [1]])
    test("empty", None, [])
    test("right-child", TreeNode(1, None, TreeNode(2)), [[2], [1]])


main()


# follow-up:
# 1. zigzag -> reverse alternate rows
# 2. related problem -> trees/must/level-order.py
