# problem:
# LC 1514 Path with Maximum Probability
# Maximize the product of edge probabilities between two vertices

# clarify:
# unreachable -> zero

# design:
# max-heap + products; source = 1.0


import heapq


from collections import defaultdict, deque


# undirected edges, nodes 0..n-1; 0.0 if unreachable
# T: O((V+E)*log(V)), S: O(V+E)
def max_probability(n, edges, succ_prob, start, end):
    graph = defaultdict(list)
    for i in range(len(edges)):
        a, b = edges[i]
        graph[a].append((b, succ_prob[i]))
        graph[b].append((a, succ_prob[i]))
    best = [0.0] * n
    best[start] = 1.0
    # (-probability, node): the largest on top
    heap = [(-1.0, start)]
    while heap:
        neg, cur = heapq.heappop(heap)
        prob = -neg
        if cur == end:
            return prob
        if prob < best[cur]:
            continue
        for nxt, p in graph[cur]:
            if prob * p > best[nxt]:
                best[nxt] = prob * p
                heapq.heappush(heap, (-best[nxt], nxt))
    return 0.0


def test(label, n, edges, succ_prob, start, end, want):
    ok = max_probability(n, edges, succ_prob, start, end) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("direct", 2, [[0, 1]], [0.5], 0, 1, 0.5)
    test("unreachable", 2, [], [], 0, 1, 0)
    edges = [[0, 1], [0, 2], [2, 1]]
    test("alternate", 4, edges, [0.2, 0.9, 0.9], 0, 3, 0)


main()


# follow-up:
# 1. return path -> update predecessor on improvement
# 2. related problem -> advanced-graphs/must/network-delay.py
