# problem:
# LC 421 Maximum XOR of Two Numbers in an Array (Medium)
# max nums[i] XOR nums[j] over all pairs

# clarify:
# values -> non-negative (given); only bits 30..0 are used
# i = j allowed -> a single element gives 0
# dup values -> ok
# empty input -> 0

# design:
# per num walk a bit trie, taking the opposite bit when it exists


# T: O(31 * n), S: O(31 * n)
def find_maximum_xor(nums):
    root = {}
    best = 0
    for x in nums:
        node = root
        for i in range(30, -1, -1):
            bit = (x >> i) & 1
            node = node.setdefault(bit, {})
        node = root
        score = 0
        for i in range(30, -1, -1):
            bit = (x >> i) & 1
            if 1 - bit in node:
                score += 1 << i
                bit = 1 - bit
            node = node[bit]
        best = max(best, score)
    return best


def test(label, nums, want):
    got = find_maximum_xor(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("pair", [1, 2, 4], 6)
    test("single", [7], 0)
    test("equal", [5, 5], 0)
    test("large-bit", [1, 1073741824, 3], 1073741827)


main()


# follow-up:
# 1. online queries -> insert after querying previous keys
# 2. bounded values -> process queries in order of allowed maximum
