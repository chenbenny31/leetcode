# problem:
# LC 219 Contains Duplicate II (Easy)
# true if two equal values sit at idx i != j with |i - j| <= k

# clarify:
# k = 0 -> false, the two idx must differ
# distance exactly k -> counts
# k larger than n -> ok, same code

# design:
# the closest earlier equal value is the last one, so keep only that idx


# T: O(n), S: O(n)
def contains_nearby_duplicate(nums, k):
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i
    return False


def test(label, nums, k, want):
    got = contains_nearby_duplicate(nums, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("exactly-k", [1, 2, 3, 1], 3, True)
    test("too-far", [1, 2, 3, 1], 2, False)
    test("later-pair-closer", [1, 0, 1, 1], 1, True)
    test("k-zero", [5, 5], 0, False)


main()


# follow-up:
# 1. O(k) space -> hash set of the last k values; erase nums[i - k] as i moves
# 2. bounded memory -> evict values older than k
# 3. approximate match -> group by value buckets
