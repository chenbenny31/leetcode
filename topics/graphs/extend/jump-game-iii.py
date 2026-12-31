# problem:
# LC 1306 Jump Game III
# From index i jump by nums[i] in either direction to reach a zero

# clarify:
# cycles -> visit an index once

# design:
# BFS with visited


from collections import deque


# T: O(n), S: O(n)
def can_reach_zero(nums, start):
    n = len(nums)
    visited = [False] * n
    visited[start] = True
    q = deque()
    q.append(start)
    while q:
        cur = q.popleft()
        if nums[cur] == 0:
            return True
        for nxt in [cur + nums[cur], cur - nums[cur]]:
            if 0 <= nxt < n and not visited[nxt]:
                visited[nxt] = True
                q.append(nxt)
    return False


def test(label, nums, start, want):
    ok = can_reach_zero(nums, start) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("reachable", [1, 0], 0, True)
    test("stuck", [2, 1], 0, False)


main()


# follow-up:
# 1. minimum jumps -> BFS with distances
# 2. related problem -> intervals-greedy/must/jump-game.py
