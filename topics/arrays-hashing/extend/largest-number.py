# problem:
# LC 179 Largest Number (Medium)
# arrange non-negative ints to form the largest num, returned as a str

# clarify:
# all zeros -> "0", not "00"
# result past any int type -> ok, it is built as a str
# empty input -> not allowed (n >= 1); strs[0] is read

# design:
# sort by concatenation
# put a before b when a + b > b + a


class Part(str):
    def __lt__(self, other):
        return self + other > other + self


# T: O(n log n * L) for L-digit nums, S: O(n * L)
def largest_number(nums):
    parts = sorted(nums, key=Part)
    if not parts or parts[0] == 0:
        return "0"
    return "".join([str(x) for x in parts])


def test(label, nums, want):
    got = largest_number(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("prefix-order", [8, 89, 898], '898988')
    test("same-prefix", [12, 121], '12121')
    test("all-zeros", [0, 0], '0')
    test("single", [10], '10')


main()


# follow-up:
# 1. smallest concatenation -> reverse the comparison
# 2. ties -> use stable order for equal concatenations
