# 10 · Fewest Partitions to Hold the Data (Cloudflare phone screen, 2025-05)
# partitions[k] = capacity of disk partition k, used[k] = data on it now. Data can be
# moved between partitions in chunks. Return the fewest partitions that can hold all
# the data: [10, 15, 15, 20] with [5, 10, 15, 5] -> 2 (the 20 and one 15)
#
# clarify:
# data splits freely -> yes, so only the total matters, not which piece goes where
# no data at all -> 0
# total fills the picked ones exactly -> that count is enough
# data always fits -> yes (used[k] <= partitions[k]); -1 if it somehow does not

import heapq


# core idea: only the total matters, so take the largest partitions first until their
# capacity covers it
# T: O(n log n), S: O(n) for the sorted copy
def min_partitions(partitions, used):
    need = sum(used)
    sizes = sorted(partitions, reverse=True)
    cnt = 0
    for size in sizes:
        if need <= 0:
            break
        need -= size
        cnt += 1
    if need > 0:
        return -1
    return cnt


# ==================== follow-up 1 ====================
# data cannot split (whole files) -> bin packing, NP-hard; first-fit decreasing

# can first-fit decreasing place every file into the partitions with room `caps`
def fits(caps, files):
    room = list(caps)
    for f in files:
        placed = False
        for i in range(len(room)):
            if room[i] >= f:
                room[i] -= f
                placed = True
                break
        if not placed:
            return False
    return True


# files can't split: try the k largest partitions for k = 0, 1, 2, ... A heuristic:
# exact bin packing is NP-hard, and FFD may need one more partition than optimal
# T: O(n * n * m) for n partitions and m files
def min_partitions_whole_files(partitions, files):
    sizes = sorted(partitions, reverse=True)
    files = sorted(files, reverse=True)
    for k in range(len(sizes) + 1):
        if fits(sizes[:k], files):
            return k
    return -1


# ==================== follow-up 2 ====================
# without sorting everything -> max-heap, pop until covered: O(n + k log n)

# heapify is O(n); only the k picked partitions are popped: O(n + k log n)
def min_partitions_heap(partitions, used):
    need = sum(used)
    # negated sizes, so the min-heap pops the largest partition first
    heap = [-p for p in partitions]
    heapq.heapify(heap)
    cnt = 0
    while need > 0 and heap:
        size = -heapq.heappop(heap)
        need -= size
        cnt += 1
    if need > 0:
        return -1
    return cnt


# ==================== follow-up 3 ====================
# small capacities -> counting sort by size: O(n + max size)

# sizes are small ints: count them, then walk from the largest size down
# T: O(n + max size), S: O(max size)
def min_partitions_counting(partitions, used):
    need = sum(used)
    if need <= 0:
        return 0
    if not partitions:
        return -1
    # cnt_of[s] = num of partitions with capacity s
    cnt_of = [0] * (max(partitions) + 1)
    for p in partitions:
        cnt_of[p] += 1
    cnt = 0
    for size in range(len(cnt_of) - 1, 0, -1):
        for _ in range(cnt_of[size]):
            need -= size
            cnt += 1
            if need <= 0:
                return cnt
    return -1


# ==================== follow-up 4 ====================
# fewest bytes moved -> keep what already sits on the picked partitions, move the rest

# bytes moved when keeping the largest partitions (ties: the fuller one): data already
# on a kept partition stays. The true min among every set of k partitions that holds
# the total is a knapsack; this greedy pick is the one to say first
def bytes_to_move(partitions, used):
    total = sum(used)
    order = sorted(range(len(partitions)), key=lambda i: (-partitions[i], -used[i]))
    room = 0
    kept = 0
    for i in order:
        if room >= total:
            break
        room += partitions[i]
        kept += used[i]
    return total - kept


# ==================== follow-up 5 ====================
# in place, O(1) extra -> partitions.sort(reverse=True) if mutating the input is fine

# sorts the caller's list: say so before doing it
def min_partitions_in_place(partitions, used):
    need = sum(used)
    partitions.sort(reverse=True)
    cnt = 0
    for size in partitions:
        if need <= 0:
            break
        need -= size
        cnt += 1
    if need > 0:
        return -1
    return cnt


# ==================== tests ====================


def test(label, partitions, used, want):
    print(label, "PASS" if min_partitions(partitions, used) == want else "FAIL")


def main():
    test("statement-example", [10, 15, 15, 20], [5, 10, 15, 5], 2)
    test("no-data", [10, 20], [0, 0], 0)
    test("exact-fill", [10, 10], [10, 10], 2)
    test("one-big-holds-all", [5, 30, 5], [5, 5, 5], 1)
    test("largest-not-first-in-input", [5, 10, 20], [5, 10, 5], 1)
    test("does-not-fit", [5], [7], -1)
    test("no-partitions", [], [], 0)


main()

# follow-up:
# 1. data cannot split (whole files) -> bin packing, NP-hard; first-fit decreasing
# 2. without sorting everything -> max-heap, pop until covered: O(n + k log n)
# 3. small capacities -> counting sort by size: O(n + max size)
# 4. fewest bytes moved -> keep what already sits on the picked partitions, move the rest
# 5. in place, O(1) extra -> partitions.sort(reverse=True) if mutating the input is fine
