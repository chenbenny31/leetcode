# problem:
# LC 785 Is Graph Bipartite? (Medium)
# graph[u] = neighbors of node u; can the nodes be split into two sets so that every
# edge joins nodes from different sets?

# clarify:
# directed? -> no, undirected
# connected? -> maybe not, start from every node
# self-loop -> not bipartite
# no edges -> True

# design:
# BFS 2-coloring
# BFS from every uncolored node; neighbors get the other color; a same-color edge means
# an odd cycle


from collections import deque


# T: O(V + E), S: O(V)
def is_bipartite(graph):
    n = len(graph)
    # color[u] = 0 / 1, -1 = not visited yet
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        # colored nodes whose neighbors are unchecked
        q = deque([start])
        while q:
            cur = q.popleft()
            for nxt in graph[cur]:
                if color[nxt] == -1:
                    color[nxt] = 1 - color[cur]
                    q.append(nxt)
                elif color[nxt] == color[cur]:
                    return False
    return True


def test(label, graph, want):
    ok = is_bipartite(graph) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("square", [[1, 3], [0, 2], [1, 3], [0, 2]], True)
    test("triangle", [[1, 2], [0, 2], [0, 1]], False)
    test("odd-far", [[1], [0], [3, 4], [2, 4], [2, 3]], False)
    test("isolated", [[]], True)


main()


# ==================== follow-up 1 ====================
# standalone: graphs/extend/possible-bipartition.py
# edge list / dislike pairs (LC 886) -> build the graph both ways, same BFS

# people 1..n. T: O(n + E), S: O(n + E)
def possible_bipartition(n, dislikes):
    # graph[u] = people u dislikes, both directions
    graph = []
    for _ in range(n):
        graph.append([])
    for a, b in dislikes:
        graph[a - 1].append(b - 1)
        graph[b - 1].append(a - 1)

    # color[u] = 0 / 1, -1 = not visited yet
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        # colored nodes whose neighbors are unchecked
        q = deque([start])
        while q:
            cur = q.popleft()
            for nxt in graph[cur]:
                if color[nxt] == -1:
                    color[nxt] = 1 - color[cur]
                    q.append(nxt)
                elif color[nxt] == color[cur]:
                    return False
    return True


# ==================== follow-up 2 ====================
# union-find -> union all neighbors of u; u in the same set as a neighbor = False

def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def unite(parent, size, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)
    if root_a == root_b:
        return False
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True


# T: O(E * alpha), S: O(V)
def is_bipartite_union_find(graph):
    n = len(graph)
    parent = []
    for u in range(n):
        parent.append(u)
    size = [1] * n
    for u in range(n):
        for v in graph[u]:
            if find(parent, u) == find(parent, v):
                return False
            # all neighbors of u belong to the other side
            unite(parent, size, graph[u][0], v)
    return True
