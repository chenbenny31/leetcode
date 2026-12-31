# problem:
# LC 1944 Number of Visible People in a Queue (Hard)
# for each person count those to the right they see: all between are shorter than both

# clarify:
# equal heights -> cannot happen (given distinct); ties are not handled
# last person -> 0
# output -> one count per person, in queue order

# design:
# monotonic stack
# from the right: i sees each height it pops plus the taller one left


# T: O(n), S: O(n)
def can_see_persons_count(heights):
    res = [0] * len(heights)
    stack = []
    for i in range(len(heights) - 1, -1, -1):
        while stack and stack[-1] < heights[i]:
            stack.pop()
            res[i] += 1
        if stack:
            res[i] += 1
        stack.append(heights[i])
    return res


def test(label, heights, want):
    got = can_see_persons_count(heights)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("descending", [3, 2, 1], [1, 1, 0])
    test("valley", [5, 1, 2, 6], [3, 1, 1, 0])
    test("peak", [4, 2, 3, 1], [2, 1, 1, 0])
    test("single", [4], [0])


main()


# follow-up:
# 1. nearest taller person -> read the stack top after popping
# 2. visibility to left -> scan forward instead
