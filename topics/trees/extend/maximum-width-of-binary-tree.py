# problem:
# LC 662 Maximum Width of Binary Tree
# Return maximum width counting gaps between each level's outermost nodes

# clarify:
# leading and trailing gaps -> excluded

# design:
# normalize complete-tree indices by the first position at each level


from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(width)
def width_of_binary_tree(root):
    if not root:
        return 0
    queue = deque([(root, 0)])
    best = 0
    while queue:
        base = queue[0][1]
        best = max(best, queue[-1][1] - base + 1)
        for _ in range(len(queue)):
            cur, pos = queue.popleft()
            pos -= base
            if cur.left:
                queue.append((cur.left, 2 * pos))
            if cur.right:
                queue.append((cur.right, 2 * pos + 1))
    return best


def test(label, root, want):
    ok = width_of_binary_tree(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2), TreeNode(3))
    r.left.left = TreeNode(4)
    r.right.right = TreeNode(5)
    test("width", r, 4)
    test("empty", None, 0)


main()


# follow-up:
# 1. ignore gaps -> take maximum BFS layer size
# 2. related problem -> trees/must/level-order.py
