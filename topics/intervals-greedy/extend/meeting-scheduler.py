# problem:
# LC 1229 Meeting Scheduler
# Return the earliest shared slot of the given duration for two people

# clarify:
# availability -> nonoverlapping half-open ranges per person

# design:
# intersect current ranges and advance the earlier end


# T: O(m*log(m)+n*log(n)), S: O(m+n)
def min_available_duration(a, b, duration):
    a = sorted(a)
    b = sorted(b)
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        left = max(a[i][0], b[j][0])
        right = min(a[i][1], b[j][1])
        if right - left >= duration:
            return [left, left + duration]
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return []


def test(label, a, b, duration, want):
    ok = min_available_duration(a, b, duration) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlap", [[1, 6]], [[2, 5]], 3, [2, 5])
    test("touching", [[0, 1]], [[1, 2]], 1, [])
    test("later", [[5, 9]], [[1, 3], [6, 8]], 2, [6, 8])


main()


# follow-up:
# 1. more people -> heap of ends with maximum start
# 2. related problem -> intervals-greedy/must/merge-intervals.py
