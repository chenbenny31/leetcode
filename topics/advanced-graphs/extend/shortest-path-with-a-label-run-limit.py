# problem:
# LC 3970 practice variant — Shortest Path With a Label Run Limit
# Minimize cost from 0 to n-1 with no run of more than k same-labeled vertices

# clarify:
# practice variant -> directed nonnegative edges, count the start, -1 if unreachable

# design:
# Dijkstra with a separate distance for each node and run length


from heapq import heappop, heappush


# T: O(k*(V+E)*log(k*E+2)), S: O(k*(V+E))
def min_cost(labels, edges, k):
    n = len(labels)
    if not n or k < 1:
        return -1
    graph = [[] for _ in range(n)]
    for a, b, weight in edges:
        graph[a].append((b, weight))
    dist = {(0, 1): 0}
    heap = [(0, 0, 1)]
    while heap:
        cost, cur, run = heappop(heap)
        if cost != dist[(cur, run)]:
            continue
        if cur == n - 1:
            return cost
        for nxt, weight in graph[cur]:
            length = run + 1 if labels[nxt] == labels[cur] else 1
            state = (nxt, length)
            if length <= k and cost + weight < dist.get(state, float("inf")):
                dist[state] = cost + weight
                heappush(heap, (cost + weight, nxt, length))
    return -1


def test(label, labels, edges, k, want):
    ok = min_cost(labels, edges, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    edges = [[0, 1, 1], [1, 2, 1], [0, 2, 5]]
    test("limit", 'aaa', edges, 2, 5)
    test("alternating", 'aba', edges, 1, 2)
    test("repeated", "aa", [[0, 1, 1]], 1, -1)
    test("single", "a", [], 1, 0)
    test("zero-limit", "a", [], 0, -1)


main()


# follow-up:
# 1. recover path -> store a predecessor state for every improvement
# 2. related problem -> advanced-graphs/must/network-delay.py
