"""
return the node vals level order, left to right

clarify:
    empty tree -> []
"""

from collections import deque

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# BFS: queue size per round is the size of one level
# T: O(n), S: O(w), w = level-width
def level_order(root):
    if not root:
        return []
    out = []
    q = deque()  # deque takes iter obj, e.g. [root]
    q.append(root)
    while q:
        level = []
        for _ in range(len(q)):
            cur = q.popleft()
            level.append(cur.val)
            if cur.left:
                q.append(cur.left)
            if cur.right:
                q.append(cur.right)
        out.append(level)
    return out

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

# zigzag -> rev other level before append it, if len(out) % 2 == 1: level.reverse()
# right side view -> last val of each level
# bottom-up -> rev out at end
