# problem:
# LC 742 Closest Leaf in a Binary Tree
# Return a nearest leaf value to a node with value k

# clarify:
# edges -> traversable in either direction

# design:
# add parent links and run BFS from the requested node until the first leaf


from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# val of a nearest leaf from the node with val k
# T: O(n), S: O(n)
def closest_leaf(root, k):
    graph = defaultdict(list)
    leaves = set()

    def dfs(node):
        if not node.left and not node.right:
            leaves.add(node.val)
        for child in [node.left, node.right]:
            if child:
                graph[node.val].append(child.val)
                graph[child.val].append(node.val)
                dfs(child)

    dfs(root)
    q = deque([k])
    seen = {k}
    while q:
        cur = q.popleft()
        if cur in leaves:
            return cur
        for nxt in graph[cur]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return -1


def test(label, root, k, want):
    ok = closest_leaf(root, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    r = TreeNode(1, TreeNode(2))
    test("nearest", r, 1, 2)
    test("single", TreeNode(7), 7, 7)


main()


# follow-up:
# 1. many queries -> multi-source BFS from leaves
# 2. related problem -> trees/must/nodes-distance-k.py
