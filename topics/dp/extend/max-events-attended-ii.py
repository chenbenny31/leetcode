# problem:
# LC 1751 Maximum Number of Events That Can Be Attended II (Hard)
# attend at most k whole events {start, end, value}, one at a time, days inclusive;
# return the largest total value

# clarify:
# one ends on the day the next starts -> they conflict
# fewer than k events taken -> allowed
# input order -> any; events is sorted in place

# design:
# DP + binary search
# sort by start; skip event i, or take it and jump to the first later start


# T: O(n log n + n * k), S: O(n) for two DP rows
def max_value(events, k):
    events.sort()
    n = len(events)
    after = []
    for start, end, value in events:
        lo = 0
        hi = n
        while lo < hi:
            mid = (lo + hi) // 2
            if events[mid][0] <= end:
                lo = mid + 1
            else:
                hi = mid
        after.append(lo)
    dp = [0] * (n + 1)
    for _ in range(k):
        nxt = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            nxt[i] = max(nxt[i + 1], events[i][2] + dp[after[i]])
        dp = nxt
    return dp[0]


def test(label, events, k, want):
    got = max_value(events, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("k-limits", [[1, 3, 5], [4, 5, 6], [2, 6, 9]], 1, 9)
    test("two-best", [[1, 3, 5], [4, 5, 6], [2, 6, 9]], 2, 11)
    test("touching-conflict", [[1, 2, 3], [2, 3, 4]], 2, 4)


main()


# follow-up:
# 1. recover events -> save take/skip decisions
# 2. unlimited selections -> use one suffix DP pass
