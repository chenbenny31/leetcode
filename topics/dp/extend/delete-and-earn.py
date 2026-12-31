# problem:
# LC 740 Delete and Earn
# Earn the value of each deleted number and exclude its adjacent values

# clarify:
# copies -> collect every selected value's copies

# design:
# total per value, then rob over the values


# LC 740: taking x earns every copy of x and deletes all x - 1 and x + 1, so values
# act like houses in a row: total[v] = v * (count of v), then rob over v
# T: O(n+maxValue), S: O(maxValue)
def delete_and_earn(nums):
    if not nums:
        return 0
    total = [0] * (max(nums) + 1)
    for x in nums:
        total[x] += x

    # best total up to the previous house, and up to the one before it
    prev = 0
    prev2 = 0
    for x in total:
        cur = max(prev, prev2 + x)
        prev2 = prev
        prev = cur
    return prev


def test(label, nums, want):
    ok = delete_and_earn(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("duplicates", [2, 2, 3], 4)
    test("separate", [1, 3], 4)
    test("empty", [], 0)


main()


# follow-up:
# 1. sparse values -> sort keys and test adjacency
# 2. related problem -> dp/must/house-robber.py
