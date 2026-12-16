# T: O((V+E)logV), S: O(V+E)
def network_delay_time(times, n, k):
    graph = defaultdict(list)
    for u, v, wt in times:
        graph[u].append((v, w))

    dist = {}  # dist[v] is shortest time from k -> v
    heap = [(0, k)]  # (time, node)
    while heap:
        cur_time, cur = heapq.heappop(heap)
        if cur in dist:
            continue
        dist[cur] = cur_time
        for nxt, delay in graph[cur]:
            if nxt not in dist:
                heapq.heappush(heap, (cur_time + dealy, nxt))
    if len(dist) < n:
        return -1
    return max(dist.values())


# T: O(V*E), S: O(V)
def bellman_ford(n, edges, src):
    INF = float("inf")
    dist = [INF] * n
    dist[src] = 0

    for _ in range(n - 1):
        changed = False
        for u, v, wt in edges:
            if dist[u] != INF and dist[u] + wt < dist[v]:
                dist[v] = dist[u] + wt
                changed = True
            if not changed:
                break

    for u, v, wt in edges:  # neg cycle from src
        if dist[u] != INF and dist[u] + wt < dist[v]:
            return None
    return dist
