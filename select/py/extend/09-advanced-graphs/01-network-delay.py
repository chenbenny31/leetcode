# LC 743 Network Delay Time (Medium) — Dijkstra with a min-heap
# directed edges times[i] = [u, v, w], nodes 1..n; a signal starts at k; return the time
# until every node has it, or -1 if some node never gets it
#
# clarify:
# nodes -> 1-indexed
# weights -> >= 0, else Bellman-Ford
# parallel edges -> ok
# unreachable node -> -1
# ranges -> n <= 100, w <= 100, int sums safe

import heapq
from collections import defaultdict, deque

# INT_MAX / LLONG_MAX in C++
INF = float("inf")


# core idea: Dijkstra from k; the first pop of a node = its shortest time; ans = max
# T: O((V + E) log V), S: O(V + E)
def network_delay_time(times, n, k):
    # graph[u] = (v, w) for each edge u -> v taking w
    graph = []
    for _ in range(n + 1):
        graph.append([])
    for u, v, w in times:
        graph[u].append((v, w))
    # dist[v] = best known time k -> v
    dist = [INF] * (n + 1)
    dist[k] = 0
    # (time, node), earliest first
    heap = [(0, k)]
    while heap:
        cur_time, cur = heapq.heappop(heap)
        # stale entry: cur already settled with a smaller time
        if cur_time > dist[cur]:
            continue
        for nxt, delay in graph[cur]:
            nxt_time = cur_time + delay
            if nxt_time < dist[nxt]:
                dist[nxt] = nxt_time
                heapq.heappush(heap, (nxt_time, nxt))
    result = 0
    for v in range(1, n + 1):
        if dist[v] == INF:
            return -1
        result = max(result, dist[v])
    return result


# dist[v] from src over graph[u] = list of (v, w); nodes 0..n-1
def dijkstra(graph, src):
    dist = [INF] * len(graph)
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, cur = heapq.heappop(heap)
        if d > dist[cur]:
            continue
        for nxt, w in graph[cur]:
            if d + w < dist[nxt]:
                dist[nxt] = d + w
                heapq.heappush(heap, (d + w, nxt))
    return dist


# ==================== follow-up 1 ====================
# return the path -> prev[nxt] = cur when dist[nxt] improves; walk back, reverse

# nodes of a shortest path src -> dst, [] if unreachable. T: O((V + E) log V)
def shortest_path(times, n, src, dst):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    dist = [INF] * (n + 1)
    dist[src] = 0
    # prev[v] = node before v on the best path, -1 = none
    prev = [-1] * (n + 1)
    heap = [(0, src)]
    while heap:
        d, cur = heapq.heappop(heap)
        if d > dist[cur]:
            continue
        for nxt, w in graph[cur]:
            if d + w < dist[nxt]:
                dist[nxt] = d + w
                prev[nxt] = cur
                heapq.heappush(heap, (d + w, nxt))
    if dist[dst] == INF:
        return []
    path = []
    cur = dst
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return path


# ==================== follow-up 3 ====================
# negative weights -> Bellman-Ford, n - 1 rounds; the n-th round improves = cycle

# dist list (pos 0 unused), None if a negative cycle is reachable. T: O(V * E), S: O(V)
def bellman_ford(times, n, k):
    dist = [INF] * (n + 1)
    dist[k] = 0
    for i in range(n):
        changed = False
        for u, v, w in times:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            return dist
        if i == n - 1:
            return None
    return dist


# ==================== follow-up 4 ====================
# max probability (LC 1514) -> max-heap + products; source = 1.0

# undirected edges, nodes 0..n-1; 0.0 if unreachable. T: O((V + E) log V)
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


# ==================== follow-up 5 ====================
# flights with times, least total layover -> Dijkstra over flights; edge cost = wait

# flights[i] = (from, to, depart, arrive); -1 if dst is unreachable
# T: O(F^2 log F), S: O(F)
def least_layover(flights, src, dst):
    if src == dst:
        return 0
    # by_from[city] = ids of the flights leaving city
    by_from = defaultdict(list)
    for flight_id in range(len(flights)):
        by_from[flights[flight_id][0]].append(flight_id)
    # wait[f] = least total wait to be on flight f
    wait = [INF] * len(flights)
    heap = []
    for flight_id in by_from[src]:
        wait[flight_id] = 0
        heapq.heappush(heap, (0, flight_id))
    while heap:
        total, flight_id = heapq.heappop(heap)
        if total > wait[flight_id]:
            continue
        city = flights[flight_id][1]
        arrive = flights[flight_id][3]
        if city == dst:
            return total
        for nxt_id in by_from[city]:
            depart = flights[nxt_id][2]
            if depart < arrive:
                continue
            nxt_total = total + depart - arrive
            if nxt_total < wait[nxt_id]:
                wait[nxt_id] = nxt_total
                heapq.heappush(heap, (nxt_total, nxt_id))
    return -1


# ==================== follow-up 7 ====================
# weights 0 / 1 (min edge reversals) -> 0-1 BFS with a deque, O(V + E)

# nodes 0..n-1; fewest edges to flip so a path src -> dst exists, -1 if none
def min_reversals(n, edges, src, dst):
    # graph[u] = (v, cost): 0 along an edge, 1 against it
    graph = []
    for _ in range(n):
        graph.append([])
    for u, v in edges:
        graph[u].append((v, 0))
        graph[v].append((u, 1))
    dist = [INF] * n
    dist[src] = 0
    q = deque([src])
    while q:
        cur = q.popleft()
        for nxt, cost in graph[cur]:
            if dist[cur] + cost < dist[nxt]:
                dist[nxt] = dist[cur] + cost
                # cost 0 stays in the cur layer
                if cost == 0:
                    q.appendleft(nxt)
                else:
                    q.append(nxt)
    if dist[dst] == INF:
        return -1
    return dist[dst]


# ==================== follow-up 8 ====================
# dense graph -> array Dijkstra: pick the closest unsettled node each round, O(V^2)

# same contract as network_delay_time. T: O(V^2 + E), S: O(V^2)
def network_delay_dense(times, n, k):
    # cost[u][v] = cheapest edge u -> v
    cost = []
    for _ in range(n + 1):
        cost.append([INF] * (n + 1))
    for u, v, w in times:
        cost[u][v] = min(cost[u][v], w)
    dist = [INF] * (n + 1)
    dist[k] = 0
    done = [False] * (n + 1)
    result = 0
    for _ in range(n):
        cur = -1
        for v in range(1, n + 1):
            if not done[v] and (cur == -1 or dist[v] < dist[cur]):
                cur = v
        if dist[cur] == INF:
            return -1
        done[cur] = True
        result = dist[cur]
        for v in range(1, n + 1):
            dist[v] = min(dist[v], dist[cur] + cost[cur][v])
    return result


# ==================== follow-up 9 ====================
# mandatory waypoint w -> dist(s, w) + dist(w, t); Dijkstra from s, from t on reversed

# one query needs dijkstra(graph, w) instead of the second half; many waypoints need
# both arrays. Returns -1 if impossible. T: O((V + E) log V)
def via_waypoint(times, n, s, t, waypoints):
    graph = []
    reverse = []
    for _ in range(n + 1):
        graph.append([])
        reverse.append([])
    for u, v, w in times:
        graph[u].append((v, w))
        reverse[v].append((u, w))
    from_s = dijkstra(graph, s)
    to_t = dijkstra(reverse, t)
    # best s -> t over the allowed waypoints
    best = INF
    for w in waypoints:
        best = min(best, from_s[w] + to_t[w])
    if best == INF:
        return -1
    return best


# ==================== tests ====================


def test(label, times, n, k, want):
    ok = network_delay_time(times, n, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("diamond", [[1, 2, 1], [1, 3, 4], [2, 4, 2], [3, 4, 1]], 4, 1, 4)
    test("shortcut", [[1, 2, 5], [1, 3, 1], [3, 2, 1]], 3, 1, 2)
    test("unreachable", [[1, 2, 1]], 3, 1, -1)
    test("single", [], 1, 1, 0)


main()

# follow-up:
# 1. return the path -> prev[nxt] = cur when dist[nxt] improves; walk back, reverse
# 2. at most k stops (LC 787) -> 02-cheapest-flights-k-stops (Bellman-Ford, k + 1 rounds)
# 3. negative weights -> Bellman-Ford, n - 1 rounds; the n-th round improves = cycle
# 4. max probability (LC 1514) -> max-heap + products; source = 1.0
# 5. flights with times, least total layover -> Dijkstra over flights; edge cost = wait
# 6. constraint on arrival (LC 3970 run of equal labels) -> state: dist[node][run]
# 7. weights 0 / 1 (min edge reversals) -> 0-1 BFS with a deque, O(V + E)
# 8. dense graph -> array Dijkstra: pick the closest unsettled node each round, O(V^2)
# 9. mandatory waypoint w -> dist(s, w) + dist(w, t); Dijkstra from s, from t on reversed
