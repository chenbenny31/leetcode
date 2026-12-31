# problem:
# LC 229 Majority Element II
# Find every value occurring more than n divided by three times

# clarify:
# order -> any, at most two answers

# design:
# cancel triples of distinct values, then verify both survivors


# T: O(n), S: O(1)
def majority_element(nums):
    a = 0
    b = 1
    first = 0
    second = 0
    for x in nums:
        if x == a:
            first += 1
        elif x == b:
            second += 1
        elif not first:
            a = x
            first = 1
        elif not second:
            b = x
            second = 1
        else:
            first -= 1
            second -= 1
    res = []
    for x in (a, b):
        if nums.count(x) > len(nums) // 3:
            res.append(x)
    return res


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("winners", sorted(majority_element([2, 1, 1, 2])), [1, 2])
    test("none", majority_element([1, 2, 3]), [])
    test("threshold", majority_element([1, 2, 3, 4, 5, 5, 5]), [5])


main()


# follow-up:
# 1. threshold n over k -> maintain k minus one candidates
# 2. related problem -> arrays-hashing/extend/majority-element.py
