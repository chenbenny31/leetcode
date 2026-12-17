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


# Overlapping windows for one person still describe one slot per start.
def slot_starts(windows, t):
    starts = set()
    for lo, hi in windows:
        for start in range(lo, hi, t):
            starts.add(start)
    return starts


def hosts_by_start(hosts, t):
    free = defaultdict(list)
    for host, windows in hosts.items():
        for start in slot_starts(windows, t):
            free[start].append(host)
    return free


# A = calendar expansion work, E = compatible guest-slot pairs.
# T: O(A + gE), S: O(A + E)  # g guests
# core idea: if a slot is taken, try moving its owner before giving up on the slot.
def schedule(hosts, guests, t):
    # 1. Expand availability into compatible guest and slot pairs.
    free = hosts_by_start(hosts, t)
    # graph[guest] links a guest to compatible (host, start) slots
    graph = defaultdict(list)
    for guest, windows in guests.items():
        for start in slot_starts(windows, t):
            for host in free.get(start, []):
                graph[guest].append((host, start))

    # 2. Try to reassign a slot’s owner before taking the slot.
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

    # 3. Each guest gets a fresh search through the current matching.
    for guest in guests:
        dfs(guest, set())

    out = []
    for slot, guest in owner.items():
        host, start = slot
        out.append([host, guest, [start, start + t]])
    return out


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
# The cost depends only on the slot, so try slots in chronological order.


# Each time prefix has a maximum matching, so the j-th booking is as early as possible.
# T: O(A + sE), S: O(A + E)  # s compatible slots
# core idea: reassign guests while keeping every earlier accepted slot occupied.
def schedule_early(hosts, guests, t):
    # 1. Expand availability into compatible guest and slot pairs.
    free = hosts_by_start(hosts, t)
    # graph[(start, host)] lists guests who can take that slot.
    graph = defaultdict(list)
    for guest, windows in guests.items():
        for start in slot_starts(windows, t):
            for host in free.get(start, []):
                graph[(start, host)].append(guest)

    # 2. This time each slot searches for a guest.
    booking = {}  # guest -> (start, host)

    def dfs(slot, seen):
        for guest in graph[slot]:
            if guest in seen:
                continue
            seen.add(guest)
            if guest not in booking or dfs(booking[guest], seen):
                booking[guest] = slot
                return True
        return False

    # 3. Try earlier slots first. Reassignments keep them occupied.
    for slot in sorted(graph):
        dfs(slot, set())

    out = []
    for guest, slot in booking.items():
        start, host = slot
        out.append([host, guest, [start, start + t]])
    return out


# follow-up:
# 1. one interview per host total -> match guests to hosts, save one feasible time
# 2. arbitrary starts -> overlapping slots conflict, use backtracking for small inputs
