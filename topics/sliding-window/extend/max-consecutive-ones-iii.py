# problem:
# LC 1004 Max Consecutive Ones III (Medium)
# longest run of 1s in a binary array after flipping at most k zeros

# clarify:
# empty nums -> return 0
# k = 0 -> longest run of 1s as is
# k >= num of zeros -> return n
# k -> assumed >= 0

# design:
# sliding window
# cnt zeros in window, shrink if > k


# T: O(n), S: O(1)
def longest_ones(nums, k):
    zeros = 0
    best = 0
    left = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def test(label, nums, k, want):
    got = longest_ones(nums, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("flip-one", [1, 0, 1, 1, 0, 1], 1, 4)
    test("no-flips", [1, 1, 0, 1], 0, 2)
    test("all-zeros", [0, 0, 0], 2, 2)
    test("empty", [], 3, 0)


main()


# follow-up:
# 1. exactly k zeros -> subtract two at-most counts for subarray counts
# 2. related problem -> sliding-window/must/longest-repeating-replacement.py
