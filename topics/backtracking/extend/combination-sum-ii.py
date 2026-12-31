# problem:
# LC 40 Combination Sum II (Medium)
# unique combinations summing to target, each element of candidates used at most once

# clarify:
# dup values -> allowed in the input, no dup combination in the output
# values -> assumed positive, the loop breaks once one is too big
# may candidates change -> yes, sorted in place
# no combination -> []

# design:
# backtracking, skip equal siblings
# recurse on i + 1; skip dup if i > start


# T: O(n * 2^n), S: O(n) + output
def combination_sum2(candidates, target):
    nums = sorted(candidates)
    n = len(nums)
    result = []
    path = []

    def dfs(start, remain):
        if remain == 0:
            result.append(path[:])
            return
        for i in range(start, n):
            if nums[i] > remain:
                break
            # same value already tried at this depth
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1, remain - nums[i])
            path.pop()

    dfs(0, target)
    return result


def test(label, candidates, target, want):
    got = combination_sum2(candidates, target)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("duplicates", [2, 1, 2, 1], 3, [[1, 2]])
    test("repeat-allowed-once-each", [1, 1, 1], 2, [[1, 1]])
    test("none", [4, 5], 3, [])


main()


# follow-up:
# 1. unlimited copies -> recurse at the same index
# 2. related problem -> backtracking/must/combination-sum.py
