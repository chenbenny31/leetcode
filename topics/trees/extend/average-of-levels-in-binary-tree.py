# problem:
# LC 637 Average of Levels in Binary Tree
# Return each level's arithmetic mean from top to bottom

# clarify:
# empty -> empty list

# design:
# sum exactly one queue layer at a time


from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# T: O(n), S: O(n)
def average_of_levels(root):
    if not root:
        return []
    queue = deque([root])
    res = []
    while queue:
        size = len(queue)
        total = 0
        for _ in range(size):
            cur = queue.popleft()
            total += cur.val
            if cur.left:
                queue.append(cur.left)
            if cur.right:
                queue.append(cur.right)
        res.append(total / size)
    return res


def test(label, root, want):
    ok = average_of_levels(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(3), TreeNode(4))
    test("levels", r, [1, 3.5])
    test("empty", None, [])


main()


# follow-up:
# 1. maximum per level -> track maximum instead of sum
# 2. related problem -> trees/must/level-order.py
