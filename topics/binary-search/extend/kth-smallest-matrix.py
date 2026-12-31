# problem:
# LC 378 Kth Smallest Element in a Sorted Matrix (Medium)
# kth smallest value in an n x n matrix with sorted rows and columns

# clarify:
# dup values -> counted separately
# k -> 1-based, assumed 1 <= k <= n * n
# shape -> assumed square and non-empty

# design:
# k-way heap merge
# merge the sorted rows with a heap and stop at the kth pop


import heapq


# rows and cols ascending, 1 <= k <= n * n
# T: O((n + k) log(n+1)), S: O(n)
def kth_smallest_matrix(matrix, k):
    heap = []
    m = len(matrix)
    n = len(matrix[0])
    for r in range(min(m, k)):
        heapq.heappush(heap, (matrix[r][0], r, 0))
    for _ in range(k - 1):
        _, r, c = heapq.heappop(heap)
        if c + 1 < n:
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return heap[0][0]


def test(label, matrix, k, want):
    got = kth_smallest_matrix(matrix, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [[1, 5], [2, 6]], 3, 5)
    test("last", [[1, 5], [2, 6]], 4, 6)
    test("duplicates", [[1, 1], [1, 2]], 3, 1)
    test("single-cell", [[-5]], 1, -5)


main()


# follow-up:
# 1. low memory -> count values <= mid by a staircase walk
# 2. related problem -> heap/must/merge-k-sorted-lists.py
