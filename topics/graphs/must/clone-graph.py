# problem:
# LC 133 Clone Graph (Medium)
# deep copy a connected undirected graph given one node (val + neighbors list)

# clarify:
# None input -> None
# connected? -> yes; else BFS from every node (follow-up 3)
# self-loops / parallel edges -> copied as is
# vals unique? -> not needed, key by node

# design:
# BFS over originals; clone a node on first sight, copy each edge via the dict


from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.neighbors = []


# T: O(V + E), S: O(V)
def clone_graph(node):
    if not node:
        return None
    # original -> its clone; membership = visited
    copies = {node: Node(node.val)}
    # originals whose edges are not copied yet
    q = deque([node])
    while q:
        cur = q.popleft()
        for nxt in cur.neighbors:
            if nxt not in copies:
                copies[nxt] = Node(nxt.val)
                q.append(nxt)
            copies[cur].neighbors.append(copies[nxt])
    return copies[node]


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a, b, c, d = Node(1), Node(2), Node(3), Node(4)
    a.neighbors = [b, d]
    b.neighbors = [a, c]
    c.neighbors = [b, d]
    d.neighbors = [c, a]

    root = clone_graph(a)
    left, right = root.neighbors
    opposite = left.neighbors[1]
    copies = [root, left, opposite, right]
    test("values", [n.val for n in copies], [1, 2, 3, 4])
    test("deep-copy", set(copies).isdisjoint([a, b, c, d]), True)
    test("left", left.neighbors, [root, opposite])
    test("right", right.neighbors, [opposite, root])
    test("opposite", opposite.neighbors, [left, right])

    single = Node(7)
    copy = clone_graph(single)
    test("single", (copy is single, copy.val, copy.neighbors), (False, 7, []))
    test("empty", clone_graph(None), None)


main()


# ==================== follow-up 1 ====================
# DFS version -> return the stored clone, else create + store BEFORE recursing

# T: O(V + E), S: O(V); say sys.setrecursionlimit for a long chain
def clone_graph_dfs(node):
    copies = {}

    def dfs(cur):
        if cur in copies:
            return copies[cur]
        copy = Node(cur.val)
        # stored first, so a cycle finds it instead of recursing forever
        copies[cur] = copy
        for nxt in cur.neighbors:
            copy.neighbors.append(dfs(nxt))
        return copy

    if not node:
        return None
    return dfs(node)


# ==================== follow-up 3 ====================
# disconnected graph as a node list -> same BFS from every node without a clone yet

# returns the clones in the order of nodes. T: O(V + E), S: O(V)
def clone_all(nodes):
    copies = {}
    for start in nodes:
        if start in copies:
            continue
        copies[start] = Node(start.val)
        q = deque([start])
        while q:
            cur = q.popleft()
            for nxt in cur.neighbors:
                if nxt not in copies:
                    copies[nxt] = Node(nxt.val)
                    q.append(nxt)
                copies[cur].neighbors.append(copies[nxt])
    out = []
    for node in nodes:
        out.append(copies[node])
    return out

# follow-up:
# 2. copy list with random pointer (LC 138) -> same dict: pass 1 clones, pass 2 wires
