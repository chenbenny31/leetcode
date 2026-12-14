# LC 543 Diameter of Binary Tree (Easy) — post-order height, update the answer per node
# return the num of edges on the longest path between any two nodes
#
# clarify:
# len in edges or nodes -> edges
# empty tree -> 0
# path must pass the root? -> no
# tree depth -> recursion stack O(h)

from collections import defaultdict, deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# core idea: longest path bending at a node = left height + right height edges; keep best
# T: O(n), S: O(h)
def diameter_of_binary_tree(root):
    diameter = 0

    # height of node's subtree in nodes (0 for None)
    def dfs(node):
        nonlocal diameter
        if not node:
            return 0
        left_height = dfs(node.left)
        right_height = dfs(node.right)
        # edges of the longest path whose highest node is this one
        diameter = max(diameter, left_height + right_height)
        return 1 + max(left_height, right_height)

    dfs(root)
    return diameter


# ==================== follow-up 2 ====================
# longest same-val path (LC 687) -> arm = child arm + 1 if child val == val, else 0

# len in edges. T: O(n), S: O(h)
def longest_univalue_path(root):
    best = 0

    # edges of the longest same-val chain going down from node
    def dfs(node):
        nonlocal best
        if not node:
            return 0
        left_down = dfs(node.left)
        right_down = dfs(node.right)
        left_arm = 0
        right_arm = 0
        if node.left and node.left.val == node.val:
            left_arm = left_down + 1
        if node.right and node.right.val == node.val:
            right_arm = right_down + 1
        best = max(best, left_arm + right_arm)
        return max(left_arm, right_arm)

    dfs(root)
    return best


# ==================== follow-up 3 ====================
# longest consecutive path (LC 298) -> run = parent run + 1 if val = parent + 1, else 1

# len in nodes, parent to child only. T: O(n), S: O(h)
def longest_consecutive(root):
    best = 0

    def dfs(node, parent_val, run):
        nonlocal best
        if not node:
            return
        if node.val == parent_val + 1:
            run += 1
        else:
            run = 1
        best = max(best, run)
        dfs(node.left, node.val, run)
        dfs(node.right, node.val, run)

    if root:
        dfs(root, root.val, 0)
    return best


# ==================== follow-up 4 ====================
# balanced tree (LC 110) -> dfs returns height, or -1 = unbalanced, passed straight up

# T: O(n), S: O(h)
def is_balanced(root):
    def dfs(node):
        if not node:
            return 0
        left_height = dfs(node.left)
        if left_height == -1:
            return -1
        right_height = dfs(node.right)
        if right_height == -1:
            return -1
        if abs(left_height - right_height) > 1:
            return -1
        return 1 + max(left_height, right_height)

    return dfs(root) != -1


# ==================== follow-up 5 ====================
# n-ary tree diameter -> keep the top two child heights per node; ans = max sum of two

class NaryNode:
    def __init__(self, val, children=None):
        self.val = val
        self.children = []
        if children:
            self.children = children


# T: O(n), S: O(h)
def nary_diameter(root):
    best = 0

    # height of node's subtree in nodes
    def dfs(node):
        nonlocal best
        first = 0
        second = 0
        for child in node.children:
            height = dfs(child)
            if height > first:
                second = first
                first = height
            elif height > second:
                second = height
        best = max(best, first + second)
        return 1 + first

    if root:
        dfs(root)
    return best


# ==================== follow-up 6 ====================
# general tree as graph -> BFS from any node to the farthest a, then BFS from a

# farthest node from start and its distance
def farthest(graph, start):
    q = deque([start])
    seen = {start}
    last = start
    dist = -1
    while q:
        dist += 1
        for _ in range(len(q)):
            last = q.popleft()
            for nxt in graph[last]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
    return last, dist


# edges = [a, b] pairs of one tree. T: O(n), S: O(n)
def graph_tree_diameter(edges):
    if not edges:
        return 0
    # graph[v] = neighbors of v (edge = tree edge)
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    end, _ = farthest(graph, edges[0][0])
    _, diameter = farthest(graph, end)
    return diameter


# ==================== follow-up 7 ====================
# sum of distances (LC 834) -> reroot: ans[child] = ans[parent] - size + (n - size)

# nodes 0..n-1; ans[v] = sum of distances from v to all nodes. T: O(n), S: O(n)
def sum_of_distances(n, edges):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    # BFS order from 0: every parent comes before its children
    order = [0]
    parent = [-1] * n
    depth = [0] * n
    head = 0
    while head < len(order):
        cur = order[head]
        head += 1
        for nxt in graph[cur]:
            if nxt != parent[cur]:
                parent[nxt] = cur
                depth[nxt] = depth[cur] + 1
                order.append(nxt)
    # size[v] = num of nodes in v's subtree, children added before their parent is read
    size = [1] * n
    for i in range(n - 1, 0, -1):
        size[parent[order[i]]] += size[order[i]]
    ans = [0] * n
    ans[0] = sum(depth)
    for i in range(1, n):
        cur = order[i]
        # size[cur] nodes get 1 closer, the other n - size[cur] get 1 farther
        ans[cur] = ans[parent[cur]] - size[cur] + (n - size[cur])
    return ans


# ==================== follow-up 8 ====================
# subtree of another tree (LC 572) -> same-tree check at every node, O(m * n)

def same_tree(a, b):
    if not a or not b:
        return a is None and b is None
    if a.val != b.val:
        return False
    return same_tree(a.left, b.left) and same_tree(a.right, b.right)


# T: O(m * n), S: O(h)
def is_subtree(root, sub_root):
    if same_tree(root, sub_root):
        return True
    if not root:
        return False
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)


# ==================== tests ====================


def test(label, root, want):
    ok = diameter_of_binary_tree(root) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("through-root", TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
                                  TreeNode(3)), 3)
    fork = TreeNode(2, TreeNode(3, TreeNode(5)), TreeNode(4, None, TreeNode(6)))
    test("not-through-root", TreeNode(1, fork), 4)
    test("single-node", TreeNode(1), 0)
    test("empty", None, 0)


main()

# follow-up:
# 1. max path sum (LC 124) -> dfs returns max(0, val + better child); ans = val + L + R
# 2. longest same-val path (LC 687) -> arm = child arm + 1 if child val == val, else 0
# 3. longest consecutive path (LC 298) -> run = parent run + 1 if val = parent + 1, else 1
# 4. balanced tree (LC 110) -> dfs returns height, or -1 = unbalanced, passed straight up
# 5. n-ary tree diameter -> keep the top two child heights per node; ans = max sum of two
# 6. general tree as graph -> BFS from any node to the farthest a, then BFS from a
# 7. sum of distances (LC 834) -> reroot: ans[child] = ans[parent] - size + (n - size)
# 8. subtree of another tree (LC 572) -> same-tree check at every node, O(m * n)
