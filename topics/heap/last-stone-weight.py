# problem:
# LC 1046 Last Stone Weight (Easy)
# smash the two heaviest stones until at most one is left (equal ones both go, else the
# difference stays); return its weight

# clarify:
# no stone left -> return 0
# one stone -> its weight
# input -> copied into the heap, stones is not changed

# design:
# a max-heap gives the two heaviest stones each round


from heapq import heapify, heappop, heappush


# T: O(n log n), S: O(n)
def last_stone_weight(stones):
    heap = [-x for x in stones]
    heapify(heap)
    while len(heap) > 1:
        first = -heappop(heap)
        second = -heappop(heap)
        if first != second:
            heappush(heap, second - first)
    return -heap[0] if heap else 0


def test(label, stones, want):
    got = last_stone_weight(stones)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-left", [5, 3, 1], 1)
    test("all-cancel", [4, 4, 2, 2], 0)
    test("single", [7], 7)
    test("remainder", [9, 2, 1], 6)


main()


# follow-up:
# 1. minimum possible final weight -> subset sum near half
# 2. bounded weights -> count stones in buckets
