# 19 · Video Watch Time (TikTok, Medium) — subsequence DP
# Pick videos in input order to maximize total duration. Each consecutive
# pair of chosen videos must sum to at most limit.
#
# clarify:
# repeats -> assume each idx at most once, positive durations
# single video -> assume always allowed, only pairs are constrained

# T: O(n^2), S: O(n)
# core idea: try every compatible predecessor as the previous last video.
def watch_time(times, limit):
    # dp[i] = best total ending at i, C++ long long
    dp = times[:]
    best = 0
    for i in range(len(times)):
        dur = times[i]
        max_prev = limit - dur
        for j in range(i):
            if times[j] <= max_prev:
                dp[i] = max(dp[i], dp[j] + dur)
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


# T: O(n log n), S: O(n)
# core idea: query earlier videos of duration <= limit - dur before inserting dur.
def watch_time_fenwick(times, limit):
    # 1. Map durations to sorted ranks. Equal durations share a rank.
    values = []
    for dur in sorted(times):
        if not values or values[-1] != dur:
            values.append(dur)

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

    def query(pos):
        result = (0, -1)
        while pos > 0:
            result = max(result, bit[pos])
            pos -= pos & -pos
        return result

    def update(pos, entry):
        while pos < len(bit):
            bit[pos] = max(bit[pos], entry)
            pos += pos & -pos

    # 2. Query before inserting so a video cannot follow itself.
    for i in range(len(times)):
        dur = times[i]
        max_rank = upper_bound(limit - dur)
        total, last = query(max_rank)
        prev[i] = last
        entry = (total + dur, i)
        rank = upper_bound(dur)
        update(rank, entry)
        best = max(best, entry)

    # 3. Follow predecessor indices from the best ending video.
    path = []
    idx = best[1]
    while idx != -1:
        path.append(idx)
        idx = prev[idx]
    path.reverse()
    return best[0], path

# follow-up:
# 1. unlimited replay -> unbounded if any allowed pair can repeat, check self too
