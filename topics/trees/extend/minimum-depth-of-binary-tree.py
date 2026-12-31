# problem:
# LC 111 Minimum Depth of Binary Tree
# Return the minimum number of nodes on a root-to-leaf path

# clarify:
# leaf -> both children absent

# design:
# stop BFS on the first leaf


from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(width)
def min_depth(root):
    if not root:
        return 0
    queue = deque([(root, 1)])
    while queue:
        cur, depth = queue.popleft()
        if not cur.left and not cur.right:
            return depth
        if cur.left:
            queue.append((cur.left, depth + 1))
        if cur.right:
            queue.append((cur.right, depth + 1))


def test(label, root, want):
    ok = min_depth(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2))
    test("tree", r, 2)
    test("empty", None, 0)
    test("right-child", TreeNode(1, None, TreeNode(2)), 2)


main()


# follow-up:
# 1. recover path -> record parents on enqueue
# 2. related problem -> trees/must/level-order.py
