# problem:
# LC 252 Meeting Rooms (Easy, premium)
# can one person attend all meetings [start, end)?

# clarify:
# touching meetings [1,2], [2,3] -> no clash
# no meetings -> true
# unsorted input -> sorted here, on a copy

# design:
# sort by start
# after sorting by start, a clash shows up between neighbors


# T: O(n log n), S: O(n) for sorting
def can_attend_meetings(intervals):
    intervals = sorted(intervals)
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i - 1][1]:
            return False
    return True


def test(label, intervals, want):
    got = can_attend_meetings(intervals)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("disjoint", [[5, 8], [1, 3]], True)
    test("overlap", [[1, 4], [3, 5]], False)
    test("touching", [[1, 2], [2, 3]], True)
    test("empty", [], True)


main()


# follow-up:
# 1. room count -> min-heap of ending times
# 2. return conflicts -> keep original indices when sorting
