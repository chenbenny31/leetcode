# LC 78 Subsets (Medium) — backtracking, record every node
# nums has distinct values; return all subsets (the power set), in any order
#
# clarify:
# distinct values -> yes (duplicates are LC 90)
# the empty set -> included
# order -> any, so the test sorts


# every path is one subset; extend it only with nums[start:]
def backtrack(nums, start, path, out):
    out.append(path[:])
    for i in range(start, len(nums)):
        path.append(nums[i])
        backtrack(nums, i + 1, path, out)
        path.pop()


# core idea: each node of the recursion is a subset; a child only adds a later idx, so
# no subset comes up twice
# T: O(n * 2^n), S: O(n) besides the output
def subsets(nums):
    out = []
    backtrack(nums, 0, [], out)
    return out


def normalize(sets):
    out = [sorted(s) for s in sets]
    out.sort()
    return out


def test(label, nums, want):
    ok = normalize(subsets(nums)) == normalize(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [[]])
    test("one", [1], [[], [1]])
    test("two", [1, 2], [[], [1], [2], [1, 2]])
    test("three", [1, 2, 3], [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])


main()

# follow-up:
# 1. duplicates (LC 90) -> sort; skip nums[i] == nums[i - 1] when i > start
# 2. bitmask -> for mask in range(1 << n), take nums[i] when bit i is set
# 3. size k only (LC 77) -> record only when len(path) == k
