# LC 46 Permutations (Medium) — backtracking with a used list
# nums has distinct values; return all orderings, in any order
#
# clarify:
# distinct values -> yes (duplicates are LC 47)
# empty -> one empty ordering
# order -> any, so the test sorts


# fill the next position with every unused num
def backtrack(nums, used, path, out):
    if len(path) == len(nums):
        out.append(path[:])
        return
    for i in range(len(nums)):
        if used[i]:
            continue
        used[i] = True
        path.append(nums[i])
        backtrack(nums, used, path, out)
        path.pop()
        used[i] = False


# core idea: choose -> recurse -> unchoose; used[i] marks the nums already in the path
# T: O(n * n!), S: O(n) besides the output
def permute(nums):
    out = []
    used = [False] * len(nums)
    backtrack(nums, used, [], out)
    return out


def test(label, nums, want):
    ok = sorted(permute(nums)) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [[]])
    test("one", [1], [[1]])
    test("two", [1, 2], [[1, 2], [2, 1]])
    test("three", [1, 2, 3],
         [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])


main()

# follow-up:
# 1. duplicates (LC 47) -> sort; skip i if nums[i] == nums[i - 1] and not used[i - 1]
# 2. next permutation (LC 31) -> find the drop from the right, swap, reverse the tail
# 3. k-th permutation (LC 60) -> pick each digit by k // (n - 1)!
