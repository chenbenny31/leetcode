# LC 986 Interval List Intersections (Medium) — two pointers over two sorted lists
# two lists of closed intervals, each sorted + pairwise disjoint
# return every non-empty intersection in order; shared endpoint gives [x, x]
#
# clarify:
# closed or half-open -> closed
# each list sorted + disjoint -> yes; else merge each first (LC 56)
# single-point intersections -> kept
# an empty list -> []

import heapq


# core idea: overlap of the two cur intervals = [max start, min end]; advance the one
# that ends first
# T: O(m + n), S: O(1) besides the output
def interval_intersection(first, second):
    m = len(first)
    n = len(second)
    result = []
    i = 0
    j = 0
    while i < m and j < n:
        start = max(first[i][0], second[j][0])
        end = min(first[i][1], second[j][1])
        if start <= end:
            result.append([start, end])
        # the one ending first cannot overlap anything later in the other list
        if first[i][1] < second[j][1]:
            i += 1
        else:
            j += 1
    return result


# ==================== follow-up 1 ====================
# union of the two lists -> take the smaller start; extend last output if start <= end


# T: O(m + n), S: O(1) besides the output
def interval_union(first, second):
    result = []
    i = 0
    j = 0
    while i < len(first) or j < len(second):
        if j == len(second) or (i < len(first) and first[i][0] <= second[j][0]):
            start, end = first[i]
            i += 1
        else:
            start, end = second[j]
            j += 1
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


# ==================== follow-up 3 ====================
# intersection of k lists -> fold: result = intersection(result, lists[i])


# T: O(k * N) for N intervals in total
def intersection_of_lists(lists):
    result = lists[0]
    for i in range(1, len(lists)):
        result = interval_intersection(result, lists[i])
    return result


# ==================== follow-up 4 ====================
# union of k lists -> min-heap of (start, list id, pos); pop, extend or append


# T: O(N log k), S: O(k) besides the output
def union_of_lists(lists):
    heap = []
    for list_id in range(len(lists)):
        if lists[list_id]:
            heapq.heappush(heap, (lists[list_id][0][0], list_id, 0))
    result = []
    while heap:
        start, list_id, pos = heapq.heappop(heap)
        end = lists[list_id][pos][1]
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
        if pos + 1 < len(lists[list_id]):
            heapq.heappush(heap, (lists[list_id][pos + 1][0], list_id, pos + 1))
    return result


# ==================== tests ====================


def test(label, first, second, want):
    ok = interval_intersection(first, second) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("contained", [[0, 10]], [[2, 3], [5, 6]], [[2, 3], [5, 6]])
    test("touching", [[1, 4]], [[4, 8]], [[4, 4]])
    test("one-empty", [], [[1, 5]], [])
    test("negative", [[-5, -1], [2, 3]], [[-3, 2]], [[-3, -1], [2, 2]])


main()

# follow-up:
# 1. union of the two lists -> take the smaller start; extend last output if start <= end
# 2. unsorted / overlapping lists -> merge each (LC 56) first, then the same two pointers
# 3. intersection of k lists -> fold: result = intersection(result, lists[i])
# 4. union of k lists -> min-heap of (start, list id, pos); pop, extend or append
# 5. union too big for memory -> stream both files, flush the last interval once passed
# 6. free time of all employees (LC 759) -> the gaps of the union from follow-up 4
