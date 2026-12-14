# LC 863 All Nodes Distance K in Binary Tree (Medium) — tree -> graph, then BFS
# return the vals of all nodes exactly k edges from the target, in any order
#
# clarify:
# vals -> unique, so they can key the graph
# target -> a node of the tree
# k = 0 -> [target.val]
# nothing at distance k -> []

from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: with parent edges the tree is an undirected graph; BFS k levels from target
# T: O(n), S: O(n)
def distance_k(root, target, k):
    # graph[v] = vals of v's parent and children (edge = tree edge)
    graph = defaultdict(list)

    def dfs(node):
        for child in [node.left, node.right]:
            if child:
                graph[node.val].append(child.val)
                graph[child.val].append(node.val)
                dfs(child)

    dfs(root)
    # nodes at the cur distance from target
    q = deque([target.val])
    # nodes already reached
    seen = {target.val}
    for _ in range(k):
        if not q:
            break
        for _ in range(len(q)):
            cur = q.popleft()
            for nxt in graph[cur]:
                if nxt in seen:
                    continue
                seen.add(nxt)
                q.append(nxt)
    out = []
    while q:
        out.append(q.popleft())
    return out


# ==================== follow-up 1 ====================
# parent map only -> dict child -> parent, BFS over left / right / parent with seen

# no val uniqueness needed. T: O(n), S: O(n)
def distance_k_parents(root, target, k):
    # parents[node] = its parent node, None for the root
    parents = {root: None}
    stk = [root]
    while stk:
        node = stk.pop()
        for child in [node.left, node.right]:
            if child:
                parents[child] = node
                stk.append(child)
    q = deque([target])
    seen = {target}
    for _ in range(k):
        if not q:
            break
        for _ in range(len(q)):
            node = q.popleft()
            for nxt in [node.left, node.right, parents[node]]:
                if nxt and nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
    out = []
    while q:
        out.append(q.popleft().val)
    return out


# ==================== follow-up 2 ====================
# closest leaf to target (LC 742) -> same graph, BFS until a leaf is popped

# val of a nearest leaf from the node with val k. T: O(n), S: O(n)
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


# ==================== follow-up 3 ====================
# time to burn the tree from a node (LC 2385) -> same graph, count the BFS levels

# minutes until every node is reached from the node with val start. T: O(n), S: O(n)
def burn_time(root, start):
    graph = defaultdict(list)

    def dfs(node):
        for child in [node.left, node.right]:
            if child:
                graph[node.val].append(child.val)
                graph[child.val].append(node.val)
                dfs(child)

    dfs(root)
    q = deque([start])
    seen = {start}
    minutes = -1
    while q:
        minutes += 1
        for _ in range(len(q)):
            cur = q.popleft()
            for nxt in graph[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
    return minutes


# ==================== tests ====================


# the answer comes in any order, so compare sorted
def test(label, root, target, k, want):
    ok = sorted(distance_k(root, target, k)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    # 1(2(4, 5), 3(6, 7))
    n4 = TreeNode(4)
    n2 = TreeNode(2, n4, TreeNode(5))
    n1 = TreeNode(1, n2, TreeNode(3, TreeNode(6), TreeNode(7)))
    test("k-zero", n1, n2, 0, [2])
    test("up-and-down", n1, n2, 1, [1, 4, 5])
    test("across-root", n1, n4, 3, [3])
    test("too-far", n1, n2, 5, [])


main()

# follow-up:
# 1. parent map only -> dict child -> parent, BFS over left / right / parent with seen
# 2. closest leaf to target (LC 742) -> same graph, BFS until a leaf is popped
# 3. time to burn the tree from a node (LC 2385) -> same graph, count the BFS levels
