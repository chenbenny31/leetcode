# LC 133 Clone Graph (Medium) — BFS with an original -> clone dict
# deep copy a connected undirected graph given one node (val + neighbors list)
#
# clarify:
# None input -> None
# connected? -> yes; else BFS from every node (follow-up 3)
# self-loops / parallel edges -> copied as is
# vals unique? -> not needed, key by node

from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.neighbors = []


# core idea: BFS over originals; clone a node on first sight, copy each edge via the dict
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


# ==================== tests ====================


# seen = original -> copy it was matched with
def same_graph(orig, copy, seen):
    if orig in seen:
        return seen[orig] is copy
    if orig is copy or orig.val != copy.val:
        return False
    if len(orig.neighbors) != len(copy.neighbors):
        return False
    seen[orig] = copy
    for i in range(len(orig.neighbors)):
        if not same_graph(orig.neighbors[i], copy.neighbors[i], seen):
            return False
    return True


def test(label, node):
    copy = clone_graph(node)
    if node:
        ok = same_graph(node, copy, {})
    else:
        ok = copy is None
    print(label, "PASS" if ok else "FAIL")


def main():
    n1 = Node(1)
    n2 = Node(2)
    n3 = Node(3)
    n4 = Node(4)
    n1.neighbors = [n2, n4]
    n2.neighbors = [n1, n3]
    n3.neighbors = [n2, n4]
    n4.neighbors = [n3, n1]
    test("square", n1)
    test("single-node", Node(7))
    test("empty", None)


main()

# follow-up:
# 1. DFS version -> return the stored clone, else create + store BEFORE recursing
# 2. copy list with random pointer (LC 138) -> same dict: pass 1 clones, pass 2 wires
# 3. disconnected graph as a node list -> same BFS from every node without a clone yet
