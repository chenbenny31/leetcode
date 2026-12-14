# 06 · Interview Slots (TikTok phone, Medium) — bipartite matching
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

# follow-up:
# 1. one interview per host total -> match guests to hosts, save one feasible time
# 2. arbitrary starts -> overlapping slots conflict, use backtracking for small inputs
# 3. prefer early slots -> min-cost max-flow with start time as edge cost
