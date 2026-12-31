# problem:
# LC 1567 Maximum Length of Subarray With Positive Product
# Return longest contiguous length with positive product

# clarify:
# zero -> breaks a run

# design:
# lengths pos / neg ending here


# T: O(n), S: O(1)
def get_max_len(nums):
    # len of the longest subarray ending here with a positive / negative product
    pos = 0
    neg = 0
    best = 0
    for num in nums:
        if num == 0:
            pos = 0
            neg = 0
            continue
        if num < 0:
            pos, neg = neg, pos
            # pos came from neg: 0 there means no such subarray
            if pos > 0:
                pos += 1
            neg += 1
        else:
            pos += 1
            if neg > 0:
                neg += 1
        best = max(best, pos)
    return best


def test(label, nums, want):
    ok = get_max_len(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero", [-1, -2, 0, 3], 2)
    test("negative", [-1], 0)
    test("two-negatives", [-1, 2, -3], 3)


main()


# follow-up:
# 1. negative product -> maximize the negative-ending length
# 2. related problem -> dp/must/max-product-subarray.py
