# LC 435 Non-overlapping Intervals (Medium) — greedy, sort by end, keep earliest end
# return min num of intervals to remove so the rest are pairwise non-overlapping
# touching at an endpoint is not an overlap
#
# clarify:
# touching endpoints -> not an overlap
# dup intervals -> keep one, remove the rest
# empty input -> 0
# negative coordinates -> ok, last_end starts at -inf (C++ INT_MIN)


# core idea: sort by end, keep each interval starting at or after the last kept end;
# the earliest end leaves the most room for the rest; answer = n - kept
# T: O(n log n), S: O(n) for the sorted copy
def erase_overlap_intervals(intervals):
    order = sorted(intervals, key=lambda it: it[1])
    n = len(order)
    kept = 0
    # end of last kept interval; -inf so the first is always kept
    last_end = float("-inf")
    for cur in order:
        # touching (start == last_end) is not an overlap
        if cur[0] >= last_end:
            kept += 1
            last_end = cur[1]
    return n - kept


# ==================== follow-up 2 ====================
# min arrows to burst balloons (LC 452) -> sort by end; new arrow only if start > last


# balloons are closed, so touching ones share an arrow. T: O(n log n), S: O(n)
def find_min_arrow_shots(points):
    order = sorted(points, key=lambda it: it[1])
    arrows = 0
    # x of the last arrow
    last = float("-inf")
    for start, end in order:
        if start > last:
            arrows += 1
            last = end
    return arrows


# ==================== follow-up 3 ====================
# weighted, max total profit (LC 1235) -> sort by end, take / skip dp + binary search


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


# ==================== tests ====================


def test(label, intervals, want):
    ok = erase_overlap_intervals(intervals) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("touching", [[1, 3], [3, 5], [5, 7]], 0)
    test("nested", [[1, 10], [2, 3], [4, 5]], 1)
    test("dups", [[0, 2], [0, 2]], 1)
    test("negative", [[-3, -1], [-2, 0], [-1, 1]], 1)


main()

# follow-up:
# 1. why greedy is optimal -> exchange: earliest end can replace first of any optimal set
# 2. min arrows to burst balloons (LC 452) -> sort by end; new arrow only if start > last
# 3. weighted, max total profit (LC 1235) -> sort by end, take / skip dp + binary search
