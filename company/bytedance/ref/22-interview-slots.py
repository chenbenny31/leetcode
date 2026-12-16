# 22 · Interview Slots (TikTok phone, Medium) — bipartite matching
# Hosts and guests each map names to available [start, end) intervals.
# Schedule as many guests as possible, once each, for duration t with a free host.
# Return any max schedule of [host, guest, [start, end]] rows.
#
# clarify:
# alignment -> assume positive t and all endpoints on the same t-minute grid
# capacity -> one guest per host per slot, hosts may work consecutive slots
# scale -> assume small calendars and fewer than 500 guests for recursive DFS

from collections import defaultdict


# core idea: if a slot is taken, try moving its owner before giving up on the slot.
# T: O(H + G + n * E), S: O(H + G + E) for H/G expanded slots, n guests, E edges
def schedule(hosts, guests, t):
    # available[start] = hosts free for the slot beginning at start
    available = defaultdict(list)
    for host, windows in hosts.items():
        for lo, hi in windows:
            for start in range(lo, hi, t):
                available[start].append(host)

    # graph[guest] links a guest to compatible (host, start) slots
    graph = defaultdict(list)
    for guest, windows in guests.items():
        for lo, hi in windows:
            for start in range(lo, hi, t):
                for host in available.get(start, []):
                    graph[guest].append((host, start))

    # owner[slot] = guest currently assigned to that slot
    owner = {}

    def dfs(guest, seen):
        for slot in graph[guest]:
            if slot in seen:
                continue
            seen.add(slot)
            if slot not in owner or dfs(owner[slot], seen):
                owner[slot] = guest
                return True
        return False

    for guest in guests:
        dfs(guest, set())

    res = []
    for slot, guest in owner.items():
        host, start = slot
        res.append([host, guest, [start, start + t]])
    return res


def main():
    hosts = {"a": [[0, 4]]}
    guests = {"flex": [[0, 4]], "early": [[0, 2]]}
    print("early-0-flex-2", schedule(hosts, guests, 2))
    print("no-overlap", schedule(hosts, {"late": [[4, 6]]}, 2))
    hosts = {"a": [[0, 1]], "b": [[0, 1]]}
    guests = {"x": [[0, 1]], "y": [[0, 1]], "z": [[0, 1]]}
    print("two-hosts", schedule(hosts, guests, 1))


main()


# ==================== follow-up 3 ====================
# Same aligned slots, nonnegative start times. Prefer the smallest sum of starts.
# Residual reverse edges can have negative costs, so use Bellman-Ford.


# core idea: augment a cheapest path until no path remains. Reverse edges undo
# a previous assignment when a different combination fits one more guest.
# T: O(expansion + (flow + 1) * V * E), S: O(V + E + expanded slots)
def schedule_early(hosts, guests, t):
    available = defaultdict(set)
    for host, windows in hosts.items():
        for lo, hi in windows:
            for start in range(lo, hi, t):
                available[start].add(host)

    source = 0
    sink = 1
    # graph[u] holds [destination, cost, remaining capacity, reverse edge index].
    graph = [[], []]

    def connect(u, v, cost):
        a = len(graph[u])
        b = len(graph[v])
        graph[u].append([v, cost, 1, b])
        graph[v].append([u, -cost, 0, a])

    slots = {}
    choices = []
    for guest, windows in guests.items():
        u = len(graph)
        graph.append([])
        connect(source, u, 0)
        seen = set()
        for lo, hi in windows:
            for start in range(lo, hi, t):
                if start in seen:
                    continue
                seen.add(start)
                for host in available.get(start, ()):
                    key = (host, start)
                    if key not in slots:
                        slots[key] = len(graph)
                        graph.append([])
                        connect(slots[key], sink, start)
                    connect(u, slots[key], 0)
                    choices.append((guest, host, start, graph[u][-1]))

    n = len(graph)
    while True:
        dist = [float("inf")] * n
        dist[source] = 0
        prev = [None] * n
        for _ in range(n - 1):
            changed = False
            for u in range(n):
                for edge in graph[u]:
                    v, cost, cap, rev = edge
                    if cap and dist[u] + cost < dist[v]:
                        dist[v] = dist[u] + cost
                        prev[v] = (u, edge)
                        changed = True
            if not changed:
                break
        if prev[sink] is None:
            break
        cur = sink
        while cur != source:
            u, edge = prev[cur]
            edge[2] = 0
            graph[cur][edge[3]][2] = 1
            cur = u

    out = []
    for guest, host, start, edge in choices:
        if edge[2] == 0:
            out.append([host, guest, [start, start + t]])
    return out

# follow-up:
# 1. one interview per host total -> match guests to hosts, save one feasible time
# 2. arbitrary starts -> overlapping slots conflict, use backtracking for small inputs
