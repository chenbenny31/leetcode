# problem:
# LC 1345 Jump Game IV (Hard)
# fewest jumps from idx 0 to the last idx; from i jump to i + 1, i - 1, or any j != i
# with arr[j] == arr[i]

# clarify:
# single element -> return 0
# empty arr -> assumed not to happen (len >= 1)
# long run of equal values -> its group is expanded once, then cleared

# design:
# BFS with value groups
# BFS over indices, one edge per jump


from collections import defaultdict, deque


# T: O(n), S: O(n)
def min_jumps(arr):
    indices = defaultdict(list)
    for i, x in enumerate(arr):
        indices[x].append(i)
    queue = deque([(0, 0)])
    seen = {0}
    while queue:
        i, dist = queue.popleft()
        if i == len(arr) - 1:
            return dist
        neighbors = indices.pop(arr[i], [])
        neighbors.extend([i - 1, i + 1])
        for j in neighbors:
            if 0 <= j < len(arr) and j not in seen:
                seen.add(j)
                queue.append((j, dist + 1))
    return -1


def test(label, arr, want):
    got = min_jumps(arr)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", [7], 0)
    test("value-shortcut", [5, 1, 2, 3, 5], 1)
    test("walk", [1, 2, 3, 4], 3)
    test("equal-run", [7, 7, 7, 7, 7, 1, 7], 1)


main()


# follow-up:
# 1. path -> remember first predecessor for each index
# 2. weighted jumps -> Dijkstra and expand each value when settled
