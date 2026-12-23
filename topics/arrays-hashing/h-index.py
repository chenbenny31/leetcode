# problem:
# LC 274 H-Index (Medium)
# citations[i] = citations of paper i
# return the largest h such that at least h papers have >= h citations each

# clarify:
# input sorted? -> no
# citations above n -> count as n, h can never exceed n
# no paper cited -> 0
# may modify input? -> not needed

# design:
# counting buckets capped at n
# bucket papers by min(citations, n); sum from the top until papers >= h


# T: O(n), S: O(n)
def h_index(citations):
    n = len(citations)
    counts = [0] * (n + 1)
    for x in citations:
        counts[min(x, n)] += 1
    papers = 0
    for h in range(n, -1, -1):
        papers += counts[h]
        if papers >= h:
            return h


def test(label, citations, want):
    got = h_index(citations)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [3, 0, 6, 1, 5], 3)
    test("all-above-n", [10, 8], 2)
    test("uncited", [0, 0], 0)
    test("single", [1], 1)


main()


# follow-up:
# 1. sorted citations -> binary search first citations[i] >= n - i
# 2. streaming -> keep a min-heap of papers above the current h-index
