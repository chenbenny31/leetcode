# problem:
# LC 1547 Minimum Cost to Cut a Stick
# Minimize total cutting cost equal to current segment length at each cut

# clarify:
# cuts -> distinct interior positions

# design:
# try each first cut and combine the two smaller interval costs


# a cut costs the len of the piece being cut
# T: O(c^3), S: O(c^2)
def min_cost_cuts(n, cuts):
    # both stick ends and the cuts between them, in order
    points = [0]
    for cut in sorted(cuts):
        points.append(cut)
    points.append(n)
    size = len(points)
    # dp[left][right] = min cost to make every cut strictly between them
    dp = [[0] * size for _ in range(size)]
    for gap in range(2, size):
        for left in range(size - gap):
            right = left + gap
            best = float("inf")
            for first in range(left + 1, right):
                best = min(best, dp[left][first] + dp[first][right])
            dp[left][right] = best + points[right] - points[left]
    return dp[0][size - 1]


def test(label, n, cuts, want):
    ok = min_cost_cuts(n, cuts) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", 7, [3], 7)
    test("two", 8, [2, 4], 12)


main()


# follow-up:
# 1. recover order -> save minimizing cut per interval
# 2. related problem -> dp/must/burst-balloons.py
