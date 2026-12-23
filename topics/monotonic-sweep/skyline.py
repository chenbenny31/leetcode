# problem:
# LC 218 The Skyline Problem (Hard)
# return the key points {x, height} (left end of each flat segment), ending at height 0

# clarify:
# buildings -> sorted by left edge, assumed (given); not re-sorted
# touching buildings of equal height -> one segment
# gap between buildings -> a point of height 0
# empty input -> []

# design:
# sweep line and max-heap
# at each edge x the height is the tallest building started and not ended


from heapq import heappop, heappush


# T: O(n log n), S: O(n)
def get_skyline(buildings):
    points = set()
    for left, right, height in buildings:
        points.add(left)
        points.add(right)
    res = []
    heap = [(0, float("inf"))]
    i = 0
    for x in sorted(points):
        while i < len(buildings) and buildings[i][0] == x:
            left, right, height = buildings[i]
            heappush(heap, (-height, right))
            i += 1
        while heap[0][1] <= x:
            heappop(heap)
        height = -heap[0][0]
        if not res or height != res[-1][1]:
            res.append([x, height])
    return res


def test(label, buildings, want):
    got = get_skyline(buildings)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [[1, 4, 3]], [[1, 3], [4, 0]])
    test("nested", [[0, 10, 2], [2, 5, 4]], [[0, 2], [2, 4], [5, 2], [10, 0]])
    test("touching-same-height", [[0, 3, 2], [3, 6, 2]], [[0, 2], [6, 0]])
    test("gap", [[0, 2, 1], [4, 6, 3]], [[0, 1], [2, 0], [4, 3], [6, 0]])


main()


# follow-up:
# 1. area -> sum width times previous height
# 2. unsorted buildings -> sort by left endpoint before scanning
