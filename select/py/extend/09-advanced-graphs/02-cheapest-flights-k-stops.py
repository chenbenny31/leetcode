# LC 787 Cheapest Flights Within K Stops (Medium) — Bellman-Ford, k + 1 rounds
# n cities, flights[i] = [from, to, price]; return the cheapest price src -> dst with at
# most k stops (k + 1 flights), or -1
#
# clarify:
# k -> counts stops, not flights
# src == dst -> 0
# prices -> > 0
# parallel flights -> ok, min wins
# ranges -> n <= 100, price <= 1e4, int sums safe

import heapq

# INT_MAX in C++
INF = float("inf")


# core idea: Bellman-Ford, k + 1 rounds; each round relaxes all flights from the prev dist
# T: O(k * E), S: O(V)
def find_cheapest_price(n, flights, src, dst, k):
    # dist[city] = cheapest price to city with at most (round + 1) flights
    dist = [INF] * n
    dist[src] = 0
    for _ in range(k + 1):
        # without the copy one round could chain several flights
        prev = dist[:]
        for start, end, price in flights:
            if prev[start] == INF:
                continue
            dist[end] = min(dist[end], prev[start] + price)
    if dist[dst] == INF:
        return -1
    return dist[dst]


# ==================== follow-up 1 ====================
# Dijkstra variant -> heap of (cost, city, used); skip a city seen with fewer flights

# T: O(k * E log(k * E)), S: O(k * E)
def find_cheapest_dijkstra(n, flights, src, dst, k):
    graph = []
    for _ in range(n):
        graph.append([])
    for start, end, price in flights:
        graph[start].append((end, price))
    # fewest[city] = fewest flights city was expanded with; pops come in cost order
    fewest = [INF] * n
    heap = [(0, src, 0)]
    while heap:
        cost, city, used = heapq.heappop(heap)
        if city == dst:
            return cost
        # a cheaper entry with no more flights was here already, or no flights left
        if used >= fewest[city] or used > k:
            continue
        fewest[city] = used
        for nxt, price in graph[city]:
            heapq.heappush(heap, (cost + price, nxt, used + 1))
    return -1


# ==================== follow-up 2 ====================
# BFS by levels -> k + 1 levels from src, best price per city, push only on improvement

# T: O(k * E), S: O(V + E)
def find_cheapest_bfs(n, flights, src, dst, k):
    graph = []
    for _ in range(n):
        graph.append([])
    for start, end, price in flights:
        graph[start].append((end, price))
    best = [INF] * n
    best[src] = 0
    # (city, price) reached with exactly this many flights
    level = [(src, 0)]
    for _ in range(k + 1):
        nxt_level = []
        for city, cost in level:
            for nxt, price in graph[city]:
                if cost + price < best[nxt]:
                    best[nxt] = cost + price
                    nxt_level.append((nxt, cost + price))
        level = nxt_level
    if best[dst] == INF:
        return -1
    return best[dst]


# ==================== follow-up 3 ====================
# return the route -> parent[round][city] when a relax wins, walk back from dst

# cities src .. dst, [] if there is none. T: O(k * E), S: O(k * V)
def find_cheapest_route(n, flights, src, dst, k):
    dist = [INF] * n
    dist[src] = 0
    # parent[r][city] = city flown from if round r improved city, -1 = carried over
    parent = []
    for r in range(k + 1):
        parent.append([-1] * n)
        prev = dist[:]
        for start, end, price in flights:
            if prev[start] + price < dist[end]:
                dist[end] = prev[start] + price
                parent[r][end] = start
    if dist[dst] == INF:
        return []
    route = [dst]
    city = dst
    for r in range(k, -1, -1):
        if parent[r][city] != -1:
            city = parent[r][city]
            route.append(city)
    route.reverse()
    return route


# ==================== tests ====================


def test(label, n, flights, src, dst, k, want):
    ok = find_cheapest_price(n, flights, src, dst, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    triangle = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    test("one-stop", 3, triangle, 0, 2, 1, 200)
    test("zero-stops", 3, triangle, 0, 2, 0, 500)
    test("copy-matters", 4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 10]], 0, 3, 1, 10)
    test("unreachable", 2, [], 0, 1, 1, -1)


main()

# follow-up:
# 1. Dijkstra variant -> heap of (cost, city, used); skip a city seen with fewer flights
# 2. BFS by levels -> k + 1 levels from src, best price per city, push only on improvement
# 3. return the route -> parent[round][city] when a relax wins, walk back from dst
# 4. no stop limit (LC 743) -> 01-network-delay (plain Dijkstra)
