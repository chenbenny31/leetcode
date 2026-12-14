# LC 55 Jump Game (Medium) — greedy farthest reach
# nums[i] = max jump len from pos i; start at pos 0, return if the last pos is reachable
#
# clarify:
# nums[i] is a max -> shorter jumps ok
# values >= 0 -> never jump back
# single element -> True
# empty input -> ask; here True

from collections import deque


# core idea: track the farthest pos reachable so far; fail once i > far
# T: O(n), S: O(1)
def can_jump(nums):
    # farthest pos reachable from nums[0, i)
    far = 0
    for i in range(len(nums)):
        if i > far:
            return False
        far = max(far, i + nums[i])
    return True


# ==================== follow-up 1 ====================
# min num of jumps (LC 45) -> BFS layers: at i == end do jumps += 1, end = far


# the last pos is reachable. T: O(n), S: O(1)
def min_jumps(nums):
    jumps = 0
    # last pos of the cur layer
    end = 0
    far = 0
    for i in range(len(nums) - 1):
        far = max(far, i + nums[i])
        if i == end:
            jumps += 1
            end = far
    return jumps


# ==================== follow-up 2 ====================
# return the jump path -> remember the pos that set far in each layer


# pos visited with the fewest jumps; the last pos is reachable. T: O(n), S: O(n)
def jump_path(nums):
    n = len(nums)
    path = [0]
    end = 0
    far = 0
    # pos that reaches far
    best = 0
    for i in range(n - 1):
        if i + nums[i] > far:
            far = i + nums[i]
            best = i
        if i == end:
            if best != path[-1]:
                path.append(best)
            end = far
    if n > 1:
        path.append(n - 1)
    return path


# ==================== follow-up 3 ====================
# jump exactly +/- nums[i], reach any 0 (LC 1306) -> BFS with visited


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


# ==================== tests ====================


def test(label, nums, want):
    ok = can_jump(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("over-zero", [2, 0, 0], True)
    test("stuck-on-zero", [1, 0, 1], False)
    test("single", [0], True)


main()

# follow-up:
# 1. min num of jumps (LC 45) -> BFS layers: at i == end do jumps += 1, end = far
# 2. return the jump path -> remember the pos that set far in each layer
# 3. jump exactly +/- nums[i], reach any 0 (LC 1306) -> BFS with visited, O(n)
# 4. binary str, jump len in [a, b] (LC 1871) -> cnt of reachable pos in the window
