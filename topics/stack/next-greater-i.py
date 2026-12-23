# problem:
# LC 496 Next Greater Element I (Easy)
# for each x in nums1, return the first greater value right of x in nums2, or -1

# clarify:
# nums2 values -> assumed distinct, the map is keyed by value
# nothing greater to the right -> -1
# empty nums1 -> return []
# output order -> same as nums1

# design:
# monotonic stack + hash map
# map popped values to the first larger value using a decreasing stack


# T: O(n1 + n2), S: O(n2)
def next_greater_element(nums1, nums2):
    stack = []
    greater = {}
    for x in nums2:
        while stack and stack[-1] < x:
            greater[stack.pop()] = x
        stack.append(x)
    return [greater.get(x, -1) for x in nums1]


def test(label, nums1, nums2, want):
    got = next_greater_element(nums1, nums2)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("found-and-last", [2, 4], [1, 2, 3, 4], [3, -1])
    test("same-greater", [3, 1], [3, 1, 4], [4, 4])
    test("decreasing", [4, 3], [4, 3, 2], [-1, -1])
    test("empty-query", [], [1], [])


main()


# follow-up:
# 1. duplicate values -> map indices rather than values
# 2. circular input -> scan twice and push on the first pass
