# Request router with prefix affinity (inference-infra practice, reconstructed).
# n replicas 0..n-1. requests are (time, prefix, duration), sorted by time. A request
# adds 1 to its replica's load from time until time + duration (it is done at
# time + duration, so a request arriving then no longer sees it).
# Routing: if this prefix was last sent to replica r and load[r] <= min load + slack,
# send it to r (its KV cache is warm). Otherwise send it to the replica with the
# smallest load, smallest id on ties. Remember prefix -> chosen replica.
# Return the chosen replica per request.
# core idea: min-heap of (load, replica) with lazy deletion + min-heap of finish times.

import heapq


# Each request pops finished work, reads the true min, picks, pushes.
# T: O(m log(n + m)) for m requests, S: O(n + m).
def route(n, requests, slack):
    load = [0] * n
    # by_load = (load, replica); an entry is stale when it no longer equals load[r]
    by_load = []
    for rep in range(n):
        heapq.heappush(by_load, (0, rep))
    # ends = (finish time, replica) of every request still counted in load
    ends = []
    # owner[prefix] = replica that served this prefix last
    owner = {}
    out = []

    def change(rep, delta):
        load[rep] += delta
        heapq.heappush(by_load, (load[rep], rep))

    for time, prefix, duration in requests:
        while len(ends) > 0 and ends[0][0] <= time:
            rep = heapq.heappop(ends)[1]
            change(rep, -1)

        while by_load[0][0] != load[by_load[0][1]]:
            heapq.heappop(by_load)
        least = by_load[0][1]

        pick = least
        if prefix in owner and load[owner[prefix]] <= load[least] + slack:
            pick = owner[prefix]

        owner[prefix] = pick
        change(pick, 1)
        heapq.heappush(ends, (time + duration, pick))
        out.append(pick)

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


# core idea: apply the same token delta on arrival and completion. Rebuild the
# load heap after 2n extra pushes. Completion records live until their deadline.
# T: O(n + m log(n + m + 1)), S: O(n + active requests + distinct prefixes)
def route_weighted(n, requests, slack):
    by_load = []
    for rep in range(n):
        by_load.append((0, rep))
    load = [0] * n
    ends = []
    owner = {}
    out = []

    def change(rep, delta):
        load[rep] += delta
        heapq.heappush(by_load, (load[rep], rep))
        if len(by_load) > 3 * n:
            by_load.clear()
            for idx in range(n):
                by_load.append((load[idx], idx))
            heapq.heapify(by_load)

    for time, prefix, duration, tokens in requests:
        while ends and ends[0][0] <= time:
            _, rep, cost = heapq.heappop(ends)
            change(rep, -cost)
        while by_load[0][0] != load[by_load[0][1]]:
            heapq.heappop(by_load)
        least, rep = by_load[0]
        if prefix in owner and load[owner[prefix]] <= least + slack:
            rep = owner[prefix]
        owner[prefix] = rep
        change(rep, tokens)
        heapq.heappush(ends, (time + duration, rep, tokens))
        out.append(rep)
    return out

# follow-up:
# 3. thousands of replicas -> consistent hashing on the prefix with a bounded load cap
