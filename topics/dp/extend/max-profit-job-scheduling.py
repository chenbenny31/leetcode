# problem:
# LC 1235 Maximum Profit in Job Scheduling (Hard)
# pick non-overlapping jobs [startTime, endTime) with the largest total profit

# clarify:
# one job ends when the next starts -> both can be taken
# no jobs -> return 0
# input order -> any; a copy is sorted by end time

# design:
# DP by end time + binary search
# sort by end, take / skip dp + binary search


# T: O(n log n), S: O(n)
def job_scheduling(start_time, end_time, profit):
    jobs = []
    for i in range(len(profit)):
        jobs.append((end_time[i], start_time[i], profit[i]))
    jobs.sort()
    n = len(jobs)
    # dp[i] = best profit using the first i jobs
    dp = [0] * (n + 1)
    for i in range(n):
        _, start, gain = jobs[i]
        # first job in jobs[0, i) that ends after start: all before it fit
        lo = 0
        hi = i
        while lo < hi:
            mid = (lo + hi) // 2
            if jobs[mid][0] <= start:
                lo = mid + 1
            else:
                hi = mid
        dp[i + 1] = max(dp[i], dp[lo] + gain)
    return dp[n]


def test(label, start_time, end_time, profit, want):
    got = job_scheduling(start_time, end_time, profit)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("touching", [1, 2, 3], [3, 4, 5], [5, 6, 4], 9)
    test("big-overlap", [1, 3, 3], [2, 4, 9], [3, 4, 9], 12)
    test("single", [1], [2], [7], 7)


main()


# follow-up:
# 1. capped jobs -> add a jobs-left dimension
# 2. related problem -> intervals-greedy/must/non-overlapping-intervals.py
