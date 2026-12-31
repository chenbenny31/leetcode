# problem:
# LC 47 Permutations II (Medium)
# all unique permutations of integers that may repeat

# clarify:
# dup values -> each distinct permutation once
# may nums change -> yes, sorted in place
# empty input -> one empty permutation {{}}
# output order -> lexicographic

# design:
# backtracking, equal values left to right
# sort; skip i if nums[i] == nums[i - 1] and not used[i - 1]


# LC 47: nums may repeat
# T: O(n * n!), S: O(n) beyond the output
def permute_unique(nums):
    nums = sorted(nums)
    out = []
    path = []
    used = [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            # equal values go in idx order only: if the copy at i - 1 is not in the
            # path yet, this branch repeats one already taken
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(nums[i])
            dfs()
            path.pop()
            used[i] = False

    dfs()
    return out


def test(label, nums, want):
    got = permute_unique(nums)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-twin", [2, 1, 2], [[1, 2, 2], [2, 1, 2], [2, 2, 1]])
    test("all-equal", [3, 3, 3], [[3, 3, 3]])
    test("distinct", [1, 2], [[1, 2], [2, 1]])


main()


# follow-up:
# 1. count only -> divide n! by the factorials of frequencies
# 2. related problem -> backtracking/must/permutations.py
