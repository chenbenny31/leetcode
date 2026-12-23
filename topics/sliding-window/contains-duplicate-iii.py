# problem:
# LC 220 Contains Duplicate III (Hard)
# are there i != j with abs(i - j) <= indexDiff and
# abs(nums[i] - nums[j]) <= valueDiff?

# clarify:
# indexDiff = 0 -> false, the window stays empty
# valueDiff = 0 -> looks for an equal value inside the window
# indexDiff, valueDiff -> assumed >= 0

# design:
# sliding buckets
# bucket width t + 1 makes every pair in one bucket valid, check neighbors too


# T: O(n) average, S: O(k) for index distance k
def contains_nearby_almost_duplicate(nums, k, t):
    if k <= 0 or t < 0:
        return False
    width = t + 1
    buckets = {}
    for i, x in enumerate(nums):
        bucket = x // width
        for key in (bucket - 1, bucket, bucket + 1):
            if key in buckets and abs(x - buckets[key]) <= t:
                return True
        buckets[bucket] = x
        if i >= k:
            del buckets[nums[i - k] // width]
    return False


def test(label, nums, k, t, want):
    got = contains_nearby_almost_duplicate(nums, k, t)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("near-in-window", [1, 5, 9, 4], 2, 1, True)
    test("index-too-far", [1, 5, 9, 1], 2, 0, False)
    test("negatives", [-3, 3, -2], 2, 1, True)
    test("no-overflow", [-1000000000, 1000000000], 1, 1000000000, False)
    test("zero-window", [2, 2], 0, 0, False)


main()


# follow-up:
# 1. O(n) time -> buckets of width valueDiff + 1; check own bucket and both neighbors
# 2. exact match -> use a sliding set
# 3. return indices -> store the index with each bucket value
