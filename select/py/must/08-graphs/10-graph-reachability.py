# Reachable Nodes (graph basics drill, Medium) — dict adjacency list + DFS from start
# edges = list of (u, v) pairs, each a directed edge u -> v; ids are any ints
# return every node reachable from start, in any order
#
# clarify:
# start itself -> counts as reachable (ask first: it decides every expected value)
# start in no edge -> still returns [start] (ask; the other reading returns [])
# cycles, self loops, repeated edges -> allowed; each node is returned once
# node ids -> any int, not 0 .. n - 1, so the graph is a dict, not a list
# order -> any, so the test sorts both sides before it compares

from collections import defaultdict, deque


# core idea: adjacency dict, then a DFS with an explicit stack from start; a node is
# marked when it is pushed, so it is pushed once
# T: O(V + E), S: O(V + E)
def reachable(edges, start):
    # graph[u] = nodes v with an edge u -> v
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    result = []
    seen = {start}
    # nodes seen but not expanded yet
    pending = [start]
    while pending:
        cur = pending.pop()
        result.append(cur)
        # Keep the adjacency lists as built when the current node is a sink.
        for nxt in graph.get(cur, ()):
            if nxt in seen:
                continue
            seen.add(nxt)
            pending.append(nxt)
    return result


# ==================== follow-up 1 ====================
# recursive DFS -> shorter, but a long chain hits Python's recursion limit (1000)

# T: O(V + E), S: O(V + E); recursion depth = the longest path, Python stops near 1000
def reachable_rec(edges, start):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
    seen = set()

    def dfs(cur):
        seen.add(cur)
        for nxt in graph.get(cur, ()):
            if nxt not in seen:
                dfs(nxt)

    dfs(start)
    return list(seen)


# ==================== follow-up 2 ====================
# hop count to each node -> BFS with collections.deque, dist[nxt] = dist[cur] + 1

# dist[v] = fewest edges from start to v, for every reachable v; BFS, not DFS: the
# first visit is the shortest only in BFS order. T: O(V + E), S: O(V + E)
def hop_counts(edges, start):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt in graph.get(cur, ()):
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist


# ==================== tests ====================


# the nodes come out in DFS order: print them and read
def main():
    print("no-edges", reachable([], 1))
    print("chain", reachable([(1, 2), (2, 3)], 1))
    print("direction", reachable([(1, 2)], 2))
    print("not-in-graph", reachable([(1, 2)], 9))
    print("unreachable-part", reachable([(1, 2), (3, 4)], 1))
    print("cycle", reachable([(1, 2), (2, 1)], 1))
    print("self-loop", reachable([(1, 1)], 1))
    print("repeated-edge", reachable([(1, 2), (1, 2)], 1))
    print("diamond", reachable([(1, 2), (1, 3), (2, 4), (3, 4)], 1))
    print("negative-id", reachable([(-1, -2)], -1))


main()

# follow-up:
# 1. recursive DFS -> shorter, but a long chain hits Python's recursion limit (1000)
# 2. hop count to each node -> BFS with collections.deque, dist[nxt] = dist[cur] + 1
# 3. nodes that can reach start -> build the reversed graph, same search
# 4. start in no edge must return [] -> track whether start appears while building
# 5. undirected edges -> add both directions; then union-find works too
# 6. num of connected components (LC 323) -> one search from every unseen node
# 7. is there a path start -> target -> same search, return when cur == target
