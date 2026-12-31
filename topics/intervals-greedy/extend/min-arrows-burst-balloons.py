# problem:
# LC 452 Minimum Number of Arrows to Burst Balloons (Medium)
# an arrow at x bursts every balloon whose [start, end] covers x; min arrows for all

# clarify:
# balloons touching at one point -> one arrow bursts both
# coordinates at INT_MIN / INT_MAX -> ok: compared, never subtracted
# empty input -> 0

# design:
# greedy
# sort by end; new arrow only if start > last


# balloons are closed, so touching ones share an arrow
# T: O(n log n), S: O(n)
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


def test(label, points, want):
    got = find_min_arrow_shots(points)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-shared", [[1, 3], [2, 4], [5, 6]], 2)
    test("touching", [[1, 2], [2, 3]], 1)
    test("extreme-values", [[-2147483648, 2147483647], [-2147483648, -2147483648]], 1)
    test("empty", [], 0)


main()


# follow-up:
# 1. open intervals -> treat touching endpoints as separate
# 2. related problem -> intervals-greedy/must/non-overlapping-intervals.py
