# problem:
# LC 45 Jump Game II (Medium)
# nums[i] is the max jump from idx i; return the min jumps to reach the last idx

# clarify:
# last idx unreachable -> cannot happen (given); not checked
# single element -> 0 jumps
# nums[i] = 0 -> fine as long as an earlier jump passes it

# design:
# BFS levels as ranges
# BFS layers: at i == end do jumps += 1, end = far


# the last pos is reachable
# T: O(n), S: O(1)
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


def test(label, nums, want):
    got = min_jumps(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-jumps", [1, 3, 1, 1, 1], 2)
    test("one-jump", [3, 0, 0, 0], 1)
    test("single", [0], 0)


main()


# follow-up:
# 1. jump path -> store a predecessor when extending the frontier
# 2. related problem -> intervals-greedy/must/jump-game.py
