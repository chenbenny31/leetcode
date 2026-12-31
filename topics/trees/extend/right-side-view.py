# problem:
# LC 199 Binary Tree Right Side View (Medium)
# return the values of the nodes visible from the right side, top to bottom

# clarify:
# root None -> return []
# left subtree deeper than the right -> its nodes show on the lower levels
# output shape -> one value per level

# design:
# BFS by level
# the last value of each level


from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# LC 199: the last node of each level
# T: O(n), S: O(n)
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


def test(label, root, want):
    ok = right_side_view(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    root.left.left = TreeNode(4)
    test("visible", root, [1, 3, 4])
    test("empty", None, [])


main()


# follow-up:
# 1. left view -> take the first node of each BFS layer
# 2. related problem -> trees/must/level-order.py
