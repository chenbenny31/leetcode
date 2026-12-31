# problem:
# LC 1335 Minimum Difficulty of a Job Schedule (Hard)
# split the jobs, in order, into d non-empty days; a day costs its hardest job; return
# the smallest total cost

# clarify:
# fewer jobs than days -> return -1
# job order -> fixed, each day is a contiguous block
# d -> assumed >= 1

# design:
# partition DP
# the last day takes jobs j..i-1; track its hardest job as j walks left


# T: O(d * n^2), S: O(n)
def min_difficulty(jobs, d):
    n = len(jobs)
    if n < d:
        return -1
    dp = [float("inf")] * (n + 1)
    dp[0] = 0
    for day in range(1, d + 1):
        nxt = [float("inf")] * (n + 1)
        for end in range(day, n + 1):
            peak = 0
            for j in range(end - 1, day - 2, -1):
                peak = max(peak, jobs[j])
                nxt[end] = min(nxt[end], dp[j] + peak)
        dp = nxt
    return dp[n]


def test(label, jobs, d, want):
    got = min_difficulty(jobs, d)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", [1, 9, 2], 2, 10)
    test("one-per-day", [3, 1, 2], 3, 6)
    test("one-day", [2, 7, 4], 1, 7)
    test("too-few-jobs", [5], 2, -1)


main()


# follow-up:
# 1. reconstruct schedule -> store the best last-day split
# 2. lower memory -> roll two DP rows
