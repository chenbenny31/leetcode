# problem:
# LC 632 Smallest Range Covering Elements from K Lists
# Return the narrowest interval hitting every sorted list

# clarify:
# tie -> smaller left endpoint

# design:
# extend one sorted list at a time by advancing the minimum while tracking the max


import heapq


# [lo, hi] holding a num of every non-empty array
# T: O(N*log(k)), S: O(k)
def smallest_range(arrays):
    heap = []
    cur_max = float("-inf")
    for i in range(len(arrays)):
        heapq.heappush(heap, (arrays[i][0], i, 0))
        cur_max = max(cur_max, arrays[i][0])
    best_lo = heap[0][0]
    best_hi = cur_max
    while True:
        val, list_id, pos = heapq.heappop(heap)
        if cur_max - val < best_hi - best_lo:
            best_lo = val
            best_hi = cur_max
        # the list holding the min ran out: no later range can cover it
        if pos + 1 == len(arrays[list_id]):
            return [best_lo, best_hi]
        nxt = arrays[list_id][pos + 1]
        cur_max = max(cur_max, nxt)
        heapq.heappush(heap, (nxt, list_id, pos + 1))


def test(label, arrays, want):
    ok = smallest_range(arrays) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("three-lists", [[1, 5], [3], [2, 6]], [1, 3])
    test("two-lists", [[1, 7], [6, 9]], [6, 7])


main()


# follow-up:
# 1. streaming -> keep one current element per iterator
# 2. related problem -> heap/must/merge-k-sorted-lists.py
