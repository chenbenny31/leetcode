# problem:
# LC 2251 Number of Flowers in Full Bloom (Hard)
# for each arrival time in people, count the flowers whose [start, end] range holds it

# clarify:
# bloom range ends -> both inclusive: arriving on start or end counts
# people unsorted or repeated times -> answers follow the order of people
# no flowers -> 0 for everyone

# design:
# binary search
# in bloom at t = num started (start <= t) - num ended (end < t)


# T: O((F + P) log F), S: O(F)
def full_bloom_flowers(flowers, people):
    starts = sorted([a for a, b in flowers])
    ends = sorted([b for a, b in flowers])

    def count_before(values, limit):
        lo = 0
        hi = len(values)
        while lo < hi:
            mid = (lo + hi) // 2
            if values[mid] < limit:
                lo = mid + 1
            else:
                hi = mid
        return lo
    res = []
    for t in people:
        res.append(count_before(starts, t + 1) - count_before(ends, t))
    return res


def test(label, flowers, people, want):
    got = full_bloom_flowers(flowers, people)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-overlap", [[1, 3], [2, 5]], [0, 2, 3, 6], [0, 2, 2, 0])
    test("single-day", [[4, 4]], [3, 4, 5], [0, 1, 0])
    test("no-flowers", [], [1], [0])


main()


# follow-up:
# 1. half-open ranges -> subtract ends at or before t
# 2. online inserts -> coordinate compression and Fenwick tree
