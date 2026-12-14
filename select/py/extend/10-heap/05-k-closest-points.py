# LC 973 K Closest Points to Origin (Medium) — size-k max-heap on squared distance
# return the k points [x, y] closest to (0, 0) by Euclidean dist, any order
#
# clarify:
# k range -> 1 <= k <= n
# ties at k-th dist -> any of them
# output order -> any
# coordinate range -> |x|, |y| <= 1e4, so x * x + y * y fits in a C++ int

import heapq
import random


# core idea: keep k nearest in a max-heap, evict the farthest; squared dist, no sqrt
# T: O(n log k), S: O(k)
def k_closest(points, k):
    # (-squared dist, point slot) of the k nearest so far, farthest on top
    heap = []
    for i in range(len(points)):
        x = points[i][0]
        y = points[i][1]
        heapq.heappush(heap, (-(x * x + y * y), i))
        if len(heap) > k:
            heapq.heappop(heap)
    result = []
    while heap:
        _, i = heapq.heappop(heap)
        result.append(points[i])
    return result


# ==================== follow-up 1 ====================
# O(n) average -> quickselect on squared dist, return the first k


def squared_dist(point):
    return point[0] * point[0] + point[1] * point[1]


# partition around a random pivot dist into < / == / >, keep the side that holds pos
# k - 1. T: O(n) average, O(n^2) worst; S: O(n) for the copy
def k_closest_select(points, k):
    points = points[:]
    target = k - 1
    lo = 0
    hi = len(points) - 1
    while lo < hi:
        pivot = squared_dist(points[random.randint(lo, hi)])
        # [lo, lt) < pivot, [lt, i) == pivot, (gt, hi] > pivot
        lt = lo
        i = lo
        gt = hi
        while i <= gt:
            dist = squared_dist(points[i])
            if dist < pivot:
                points[lt], points[i] = points[i], points[lt]
                lt += 1
                i += 1
            elif dist > pivot:
                points[gt], points[i] = points[i], points[gt]
                gt -= 1
            else:
                i += 1
        if target < lt:
            hi = lt - 1
        elif target > gt:
            lo = gt + 1
        else:
            break
    return points[:k]


# ==================== follow-up 4 ====================
# stream, query the k closest any time -> keep the size-k max-heap alive between adds


class KClosest:
    def __init__(self, k):
        self.k = k
        # (-squared dist, x, y) of the k nearest so far, farthest on top
        self.heap = []

    # T: O(log k)
    def add(self, x, y):
        heapq.heappush(self.heap, (-(x * x + y * y), x, y))
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

    # T: O(k)
    def query(self):
        result = []
        for _, x, y in self.heap:
            result.append([x, y])
        return result


# ==================== tests ====================


def main():
    result = k_closest([[3, 3], [1, 0], [-2, 2], [5, 5]], 2)
    print("two-nearest-expect-[1,0]-[-2,2]", result)
    print("all-expect-[1,1]-[0,2]", k_closest([[1, 1], [0, 2]], 2))
    print("origin-expect-[0,0]", k_closest([[0, 0], [-1, -1]], 1))


main()

# follow-up:
# 1. O(n) average -> quickselect on squared dist (as in 01-kth-largest), return first k
# 2. closest to (px, py) -> same heap with dx = x - px, dy = y - py
# 3. large coordinates -> squared dist in C++ long long
# 4. stream, query the k closest any time -> keep the size-k max-heap alive between adds
# 5. many queries with different centers -> k-d tree or grid of buckets
# 6. all in memory -> heapify (dist, slot), pop k times: O(n + k log n)
