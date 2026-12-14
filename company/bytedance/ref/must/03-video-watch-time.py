# 03 · Video Watch Time (TikTok, Medium) — subsequence DP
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

# follow-up:
# 1. unlimited replay -> unbounded if any allowed pair can repeat, check self too
# 2. large n -> Fenwick prefix max over durations <= limit - cur
# 3. return choices -> store predecessor idx on improvement
