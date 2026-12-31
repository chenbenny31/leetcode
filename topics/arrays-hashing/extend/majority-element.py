# problem:
# LC 169 Majority Element (Easy)
# return the element appearing more than n / 2 times

# clarify:
# majority exists -> guaranteed, majority_element does not verify it
# empty input -> assumed n >= 1

# design:
# Boyer-Moore voting: another value cancels a vote


# a value on more than half the positions must exist
# T: O(n), S: O(1)
def majority_element(nums):
    candidate = 0
    votes = 0
    for num in nums:
        if votes == 0:
            candidate = num
        if num == candidate:
            votes += 1
        else:
            votes -= 1
    return candidate


def test(label, nums, want):
    got = majority_element(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", [3, 2, 3], 3)
    test("lc-ex2", [2, 2, 1, 1, 1, 2, 2], 2)


main()


# follow-up:
# 1. no guarantee -> verify the surviving candidate's frequency
# 2. all elements appearing > n / 3 times (LC 229) -> two candidates + verify
# 3. related problem -> bit-math-matrix/must/single-number.py
