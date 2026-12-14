"""
merge overlap intervals [start, end], return them sorted by start

clarify:
    [start, end] closed -> [1,2] merge [2,3] -> [1,3]
    empty -> []
"""

# sort by start, comp cur interval either merge-extend it or start a new one
# T: O(nlogn), S: O(n)
def merge(interavals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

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
