# 11 · Request Router (infra practice) — least load with prefix affinity
# Route each (time, prefix, duration) to one of n replicas. Return replica ids.
# A request contributes one unit of load until time + duration.
#
# clarify:
# order -> nondecreasing time, finish before routing arrivals at the same time
# affinity -> reuse the last owner of this prefix if its load <= minimum + slack
# fallback -> least loaded replica, lowest id on ties

import heapq


def least_loaded(by_load, load):
    while by_load:
        count, rep = by_load[0]
        if count == load[rep]:
            return rep
        heapq.heappop(by_load)
    raise ValueError("expected at least one replica")


# T: O(n + m log(n + m)), S: O(n + m)  # n replicas, m requests
# core idea: expire finished work, discard stale loads, then check prefix affinity.
def route(n, requests, slack):
    load = [0] * n
    # by_load holds (load, replica). Ignore entries that disagree with load[rep].
    by_load = []
    for rep in range(n):
        by_load.append((0, rep))
    # ends = (finish time, replica) of every request still counted in load
    ends = []
    # owner[prefix] = replica that served this prefix last
    owner = {}
    out = []

    def update_load(rep, delta):
        load[rep] += delta
        heapq.heappush(by_load, (load[rep], rep))

    for time, prefix, dur in requests:
        # 1. Release finished work before comparing loads.
        while ends and ends[0][0] <= time:
            _, rep = heapq.heappop(ends)
            update_load(rep, -1)

        # 2. Prefer the warm replica only within the allowed slack.
        rep = least_loaded(by_load, load)
        prev_rep = owner.get(prefix)
        if prev_rep is not None and load[prev_rep] <= load[rep] + slack:
            rep = prev_rep

        # 3. Record the assignment and its release time.
        owner[prefix] = rep
        update_load(rep, 1)
        heapq.heappush(ends, (time + dur, rep))
        out.append(rep)

    return out


def test(label, n, requests, slack, want):
    print(label, "PASS" if route(n, requests, slack) == want else "FAIL")


def main():
    reqs = [
        (0, "p", 10),
        (1, "q", 10),
        (2, "p", 10),
        (3, "p", 10),
        (4, "p", 10),
        (20, "q", 1),
    ]
    test("affinity-overload-finish", 2, reqs, 1, [0, 1, 0, 0, 1, 1])


main()


# ==================== follow-up 1, 2 ====================
# Requests are (time, prefix, duration, tokens). Slack is in tokens.
# Finish times and active costs are independent of which replica was selected.


# T: O(n + m log(n + m)), S: O(n + active requests + prefixes)
# core idea: add tokens on arrival and subtract the same cost on completion.
def route_weighted(n, requests, slack):
    by_load = []
    for rep in range(n):
        by_load.append((0, rep))
    load = [0] * n
    ends = []
    owner = {}
    out = []

    def update_load(rep, delta):
        load[rep] += delta
        heapq.heappush(by_load, (load[rep], rep))

        # Rebuild after enough stale entries accumulate.
        if len(by_load) > 3 * n:
            by_load.clear()
            for idx in range(n):
                by_load.append((load[idx], idx))
            heapq.heapify(by_load)

    for time, prefix, dur, tokens in requests:
        # 1. Release finished work before comparing loads.
        while ends and ends[0][0] <= time:
            _, rep, cost = heapq.heappop(ends)
            update_load(rep, -cost)

        # 2. Prefer the warm replica only within the allowed slack.
        rep = least_loaded(by_load, load)
        prev_rep = owner.get(prefix)
        if prev_rep is not None and load[prev_rep] <= load[rep] + slack:
            rep = prev_rep

        # 3. Record the assignment and its release time.
        owner[prefix] = rep
        update_load(rep, tokens)
        heapq.heappush(ends, (time + dur, rep, tokens))
        out.append(rep)
    return out

# follow-up:
# 3. thousands of replicas -> consistent hashing on the prefix with a bounded load cap
