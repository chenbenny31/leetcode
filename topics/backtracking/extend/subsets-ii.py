# problem:
# LC 90 Subsets II (Medium)
# all unique subsets of integers that may repeat

# clarify:
# dup values -> each distinct subset once
# may nums change -> yes, sorted in place
# empty input -> {{}}

# design:
# backtracking, skip equal siblings
# sort; skip nums[i] == nums[i - 1] when i > start


# LC 90: nums may repeat; sort, and use each value once per level
# T: O(n * 2^n), S: O(n) beyond the output
def subsets_with_dup(nums):
    nums = sorted(nums)
    out = []
    # nums picked so far on the cur branch
    path = []

    def dfs(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            # the same value at the same level gives the same subsets again
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return out


def test(label, nums, want):
    got = subsets_with_dup(nums)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("duplicate", [2, 1, 2], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]])
    test("all-equal", [4, 4], [[], [4], [4, 4]])
    test("empty", [], [[]])


main()


# follow-up:
# 1. count only -> multiply frequency plus one per distinct value
# 2. related problem -> backtracking/must/subsets.py
