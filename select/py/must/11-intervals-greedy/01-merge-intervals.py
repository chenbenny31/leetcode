# LC 56 Merge Intervals (Medium) — sort by start, extend the last one
# merge all overlapping [start, end] intervals; return them sorted by start
#
# clarify:
# touching [1, 2] and [2, 3] -> overlap, merge to [1, 3]
# input order -> any; the output is sorted
# empty -> []


# core idea: sort by start; an interval that starts at or before the last merged end
# extends it, otherwise it starts a new one
# T: O(n log n), S: O(n)
def merge(intervals):
    # [start, end] lists, so the last one can be extended in place
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


# ==================== follow-up 1 ====================
# insert one interval (LC 57) -> copy those before, merge the overlaps, copy the rest

# LC 57: intervals sorted and disjoint; insert new and merge; T: O(n), S: O(n)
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


# ==================== follow-up 3 ====================
# fewest removals to make them disjoint (LC 435) -> sort by end, keep earliest ends

# LC 435: fewest removals so the rest don't overlap (touching is fine). In end order,
# keep an interval when it starts at or after the last kept end: the earliest end
# leaves the most room. T: O(n log n), S: O(n)
def erase_overlap_intervals(intervals):
    kept_end = float("-inf")
    removed = 0
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= kept_end:
            kept_end = end
        else:
            removed += 1
    return removed


# ==================== tests ====================


def test(label, intervals, want):
    ok = merge(intervals) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [])
    test("one", [[1, 2]], [[1, 2]])
    test("overlap", [[1, 3], [2, 4]], [[1, 4]])
    test("touching", [[1, 2], [2, 3]], [[1, 3]])
    test("inside", [[1, 5], [2, 3]], [[1, 5]])
    test("apart", [[1, 2], [3, 4]], [[1, 2], [3, 4]])
    test("unsorted", [[3, 4], [1, 2]], [[1, 2], [3, 4]])
    test("chain", [[1, 3], [2, 5], [4, 6]], [[1, 6]])


main()

# follow-up:
# 1. insert one interval (LC 57) -> copy those before, merge the overlaps, copy the rest
# 2. touching should stay apart -> use start < merged[-1][1]
# 3. fewest removals to make them disjoint (LC 435) -> sort by end, keep earliest ends
# 4. citation ranges (Moveworks) -> parse first, then this merge with end + 1 as touching
# 5. intersect two sorted lists (LC 986) -> two pointers, [max start, min end]
# 6. employee free time (LC 759) -> merge all; the gaps between blocks
# 7. online add / query -> sorted list of intervals; absorb the overlaps on insert
