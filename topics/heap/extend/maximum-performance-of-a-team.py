# problem:
# LC 1383 Maximum Performance of a Team
# Maximize sum of speeds times minimum efficiency for at most k people

# clarify:
# answer -> modulo 1000000007

# design:
# scan by decreasing efficiency and keep the k largest speeds in a min-heap


import heapq


# sort by efficiency high to low, keep the k largest speeds in a min-heap
# T: O(n*log(n)), S: O(n)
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


def test(label, n, speed, efficiency, k, want):
    ok = max_performance(n, speed, efficiency, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("team", 2, [1, 2], [4, 3], 2, 9)
    test("solo", 2, [2, 6], [5, 3], 1, 18)


main()


# follow-up:
# 1. maximize with exactly k -> evaluate only full heaps
# 2. related problem -> heap/must/min-cost-hire-k-workers.py
