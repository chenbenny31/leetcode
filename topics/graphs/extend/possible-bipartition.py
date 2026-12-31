# problem:
# LC 886 Possible Bipartition
# Split people into two groups separating each disliked pair

# clarify:
# IDs -> 1 through n

# design:
# two-color the undirected graph and reject an edge joining equal colors


from collections import deque


# people 1..n
# T: O(V+E), S: O(V+E)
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


def test(label, n, dislikes, want):
    ok = possible_bipartition(n, dislikes) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("edge", 2, [[1, 2]], True)
    test("odd-cycle", 3, [[1, 2], [2, 3], [3, 1]], False)


main()


# follow-up:
# 1. return groups -> collect vertices by color
# 2. related problem -> graphs/must/is-bipartite.py
