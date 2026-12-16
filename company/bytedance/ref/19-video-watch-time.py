# 19 · Video Watch Time (TikTok, Medium) — subsequence DP
# Pick videos in input order to maximize total duration. Each consecutive
# pair of chosen videos must sum to at most limit.
#
# clarify:
# repeats -> assume each idx at most once, positive durations
# single video -> assume always allowed, only pairs are constrained

# core idea: try every compatible predecessor as the previous last video.
# T: O(n^2), S: O(n)
def watch_time(times, limit):
    # dp[i] = best total ending at i, C++ long long
    dp = times[:]
    best = 0
    for i in range(len(times)):
        for j in range(i):
            if times[j] + times[i] <= limit:
                dp[i] = max(dp[i], dp[j] + times[i])
        best = max(best, dp[i])
    return best


def test(label, times, limit, want):
    ok = watch_time(times, limit) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 3, 0)
    test("solo", [8, 2], 5, 8)
    test("skip", [3, 4, 2, 3], 5, 8)


main()


# ==================== follow-up 2, 3 ====================
# Return (best total, chosen indices). Durations may repeat or exceed limit.


# core idea: query earlier videos of duration <= limit - cur before updating cur.
# T: O(n log n), S: O(n)
def watch_time_fenwick(times, limit):
    values = sorted(set(times))
    # bit[i] stores (best total, last video index) over a Fenwick range.
    bit = [(0, -1)] * (len(values) + 1)
    prev = [-1] * len(times)
    best = (0, -1)

    def upper_bound(x):
        lo = 0
        hi = len(values)
        while lo < hi:
            mid = (lo + hi) // 2
            if values[mid] <= x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    for i, cur in enumerate(times):
        pos = upper_bound(limit - cur)
        parent = (0, -1)
        while pos > 0:
            parent = max(parent, bit[pos])
            pos -= pos & -pos

        prev[i] = parent[1]
        entry = (parent[0] + cur, i)
        best = max(best, entry)
        pos = upper_bound(cur)
        while pos < len(bit):
            bit[pos] = max(bit[pos], entry)
            pos += pos & -pos

    path = []
    idx = best[1]
    while idx != -1:
        path.append(idx)
        idx = prev[idx]
    path.reverse()
    return best[0], path

# follow-up:
# 1. unlimited replay -> unbounded if any allowed pair can repeat, check self too
