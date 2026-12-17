"""
n nodes 0..n-1 with int weights[i], edges are undirected
pick a set of nodes with no two adj and max total weight

clarify:
    general graph -> NP-hard
    assume tree or forest (no cycle)
    negative weights allowed, not worth taking
"""

# tree DP, each node return (best-if-taken, best-if-skip)
# T: O(n), S: O(n)
def max_independent_set(w, edges):
    n = len(w)
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    seen = [False] * n

    def dfs(cur):
        seen[cur] = True
        take = w[cur]
        skip = 0
        for nxt in graph[cur]:
            if seen[nxt]:
                continue
            child_take, child_skip = dfs(nxt)
            take += child_skip
            skip += max(child_take, child_skip)
        return take, skip

    total = 0
    for root in range(n):
        if not seen[root]:
            take, skip = dfs(root)
            total += max(take, skip)
    return total

def test(label, w, edges, want):
    print(label, "PASS" if max_independent_set(w, edges) == want else "FAIL")


def main():
    test("path-ends", [3, 2, 3], [[0, 1], [1, 2]], 6)
    test("star-center", [10, 1, 1, 1], [[0, 1], [0, 2], [0, 3]], 10)
    test("forest-and-negative", [1, 5, 4, 4, -2], [[0, 1], [2, 3]], 9)


main()

# ring in input order, skip one endpoint of closing edge
def max_ring(w):
    def path(left, right):
        take = 0
        skip = 0
        for i in range(left, right):
            new_take = skip + w[i]
            skip = max(take, skip)
            take = new_take
        return max(take, skip)

    if len(w) < 2:
        return path(0, len(w))
    else:
        return max(path(1, len(w)), path(0, len(w) - 1))
