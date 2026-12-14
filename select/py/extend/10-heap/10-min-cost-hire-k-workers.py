# LC 857 Minimum Cost to Hire K Workers (Hard) — sort by ratio + max-heap
# hire exactly k workers; pay is proportional to quality within the group and each
# worker gets at least their wage. Return the min total pay.
#
# clarify:
# 1 <= k <= n
# quality and wage -> positive ints
# answer -> float, accepted within a small error
# same ratio -> any order

import heapq


# core idea: the group's rate is its largest wage / quality; fix it at each worker in
# ratio order, cost = rate * sum of qualities, so keep the k smallest qualities
# T: O(n log n), S: O(n)
def min_cost_to_hire_workers(quality, wage, k):
    n = len(quality)
    # (wage / quality, quality), lowest ratio first after sorting
    workers = []
    for i in range(n):
        workers.append((wage[i] / quality[i], quality[i]))
    workers.sort()
    # -quality of the group; top = largest quality, dropped first
    heap = []
    # sum of qualities in the heap
    sum_quality = 0
    best = float("inf")
    for ratio, qual in workers:
        heapq.heappush(heap, -qual)
        sum_quality += qual
        if len(heap) > k:
            sum_quality += heapq.heappop(heap)
        # ratio is the largest so far, so everyone is paid at least their wage
        if len(heap) == k:
            best = min(best, ratio * sum_quality)
    return best


# ==================== follow-up 3 ====================
# team of at most k, max sum(speed) * min(efficiency) (LC 1383) -> same shape


# sort by efficiency high to low, keep the k largest speeds in a min-heap
# T: O(n log n), S: O(n); C++ keeps best in long long, mod only at the end
def max_performance(n, speed, efficiency, k):
    engineers = []
    for i in range(n):
        engineers.append((efficiency[i], speed[i]))
    engineers.sort(reverse=True)
    heap = []
    sum_speed = 0
    best = 0
    for eff, spd in engineers:
        heapq.heappush(heap, spd)
        sum_speed += spd
        if len(heap) > k:
            sum_speed -= heapq.heappop(heap)
        # eff is the smallest so far
        best = max(best, sum_speed * eff)
    return best % 1000000007


# ==================== tests ====================


def test(label, quality, wage, k, want):
    ok = abs(min_cost_to_hire_workers(quality, wage, k) - want) < 1e-9
    print(label, "PASS" if ok else "FAIL")


def main():
    test("k-one", [2, 5], [8, 10], 1, 8.0)
    test("hire-all", [1, 2, 3], [3, 2, 3], 3, 18.0)
    test("drop-big-quality", [1, 10, 1], [1, 10, 3], 2, 6.0)
    test("fraction", [3, 2], [4, 1], 2, 20.0 / 3)


main()

# follow-up:
# 1. why pop the largest quality -> rate is fixed, so keep the k smallest qualities
# 2. no float in the sort -> C++ comparator w1 * q2 < w2 * q1; here key Fraction(w, q)
# 3. team of at most k, max sum(speed) * min(efficiency) (LC 1383) -> same shape
