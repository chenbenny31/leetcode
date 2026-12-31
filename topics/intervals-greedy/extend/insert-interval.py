# problem:
# LC 57 Insert Interval (Medium)
# insert newInterval into sorted disjoint intervals, merge overlaps, keep the order

# clarify:
# input sorted and disjoint -> assumed (given); not checked
# touching ends -> merged
# empty intervals -> {newInterval}
# caller's intervals -> not changed; a new list is returned

# design:
# three phases
# copy those before, merge the overlaps, copy the rest


# LC 57: intervals sorted and disjoint; insert new and merge
# T: O(n), S: O(n)
def insert_interval(intervals, new):
    out = []
    i = 0
    n = len(intervals)
    # entirely before new
    while i < n and intervals[i][1] < new[0]:
        out.append(intervals[i])
        i += 1
    # overlapping or touching new: absorb them
    start = new[0]
    end = new[1]
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    out.append([start, end])
    # entirely after
    while i < n:
        out.append(intervals[i])
        i += 1
    return out


def test(label, intervals, new, want):
    got = insert_interval(intervals, new)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("merge-two", [[1, 3], [6, 9], [11, 12]], [2, 7], [[1, 9], [11, 12]])
    test("gap-between", [[1, 2], [8, 9]], [4, 5], [[1, 2], [4, 5], [8, 9]])
    test("touching-end", [[1, 2]], [2, 3], [[1, 3]])
    test("empty", [], [5, 7], [[5, 7]])


main()


# follow-up:
# 1. online updates -> maintain ordered disjoint intervals
# 2. related problem -> intervals-greedy/must/merge-intervals.py
