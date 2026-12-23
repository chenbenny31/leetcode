# problem:
# LC 759 Employee Free Time (Hard, premium)
# return, in order, the finite intervals where every employee is free

# clarify:
# intervals [start, end) -> touching ones leave no free time
# time before the first or after the last interval -> not reported
# no intervals at all -> not allowed; all[0] is read
# order within a schedule -> not needed, everything is re-sorted

# design:
# merge all intervals
# sort all by start; a start past the max end so far leaves a gap


# T: O(N log N) for N intervals, S: O(N)
def employee_free_time(schedule):
    intervals = []
    for shifts in schedule:
        intervals.extend(shifts)
    intervals.sort()
    res = []
    end = None
    for left, right in intervals:
        if end is not None and left > end:
            res.append([end, left])
        if end is None or right > end:
            end = right
    return res


def test(label, schedule, want):
    got = employee_free_time(schedule)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-gaps", [[[1, 3], [6, 7]], [[2, 4]], [[2, 5], [9, 12]]], [[5, 6], [7, 9]])
    test("touching", [[[1, 2]], [[2, 3]]], [])
    test("nested", [[[1, 10]], [[2, 3], [4, 5]]], [])
    test("one-employee", [[[1, 2], [5, 6]]], [[2, 5]])


main()


# follow-up:
# 1. at least k free -> sweep active employee counts
# 2. sorted calendars -> k-way merge with a heap
