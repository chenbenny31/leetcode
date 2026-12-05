# 26 · Network Delay Time (extends must/10 and must/11, Medium) — LC 743, Dijkstra
# directed edges times[i] = [u, v, w], nodes 1..n; a signal starts at node k.
# Return the time until every node has it, or -1 if some node never gets it
#
# clarify:
# nodes -> 1-indexed
# weights -> >= 0 (negative needs Bellman-Ford)
# parallel edges -> allowed
# unreachable node -> -1

import heapq
from collections import defaultdict


# core idea: Dijkstra from k; the first pop of a node is its shortest time; the answer
# is the largest of them
# T: O((V + E) log V), S: O(V + E)
def network_delay_time(times, n, k):
    # graph[u] = list of (v, w) for each edge u -> v taking w
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    # dist[v] = shortest time k -> v, set when v is first popped
    dist = {}
    # (time, node), earliest first
    heap = [(0, k)]
    while heap:
        cur_time, cur = heapq.heappop(heap)
        # a later pop of the same node is a longer way: skip it
        if cur in dist:
            continue
        dist[cur] = cur_time
        for nxt, delay in graph[cur]:
            if nxt not in dist:
                heapq.heappush(heap, (cur_time + delay, nxt))

    if len(dist) < n:
        return -1
    return max(dist.values())


def test(label, times, n, k, want):
    print(label, "PASS" if network_delay_time(times, n, k) == want else "FAIL")


def main():
    test("single", [], 1, 1, 0)
    test("one-edge", [[1, 2, 3]], 2, 1, 3)
    test("unreachable", [[1, 2, 1]], 3, 1, -1)
    test("edge-into-start-only", [[2, 1, 1]], 2, 1, -1)
    test("longer-hop-count-wins", [[1, 2, 5], [1, 3, 1], [3, 2, 1]], 3, 1, 2)
    test("diamond", [[1, 2, 1], [1, 3, 4], [2, 4, 2], [3, 4, 1]], 4, 1, 4)
    test("parallel-edges", [[1, 2, 9], [1, 2, 2]], 2, 1, 2)
    test("cycle", [[1, 2, 1], [2, 1, 1]], 2, 2, 1)


main()

# follow-up:
# 1. return the path -> push (time, node, prev); keep prev[node] at its first pop
# 2. unweighted (hops) -> plain BFS with a deque, O(V + E)
# 3. at most k stops (LC 787) -> Bellman-Ford, k + 1 rounds over a copy of dist
# 4. negative weights -> Bellman-Ford, V - 1 rounds, O(V * E)
# 5. weights 0 / 1 -> 0-1 BFS: deque, appendleft for a 0 edge
# 6. OSPF link-state routing -> every router runs this Dijkstra on the shared topology
