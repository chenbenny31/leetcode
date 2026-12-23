# problem:
# LC 135 Candy (Hard)
# each child gets >= 1 candy and more than any lower-rated neighbor; return the min total

# clarify:
# equal neighbors -> no rule between them; either may get fewer
# empty ratings -> 0
# total overflows int? -> no at the given limits (n <= 2e4)

# design:
# two passes
# left pass fixes the left-neighbor rule, right pass the right one; take max


# T: O(n), S: O(n)
def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)


def test(label, ratings, want):
    got = candy(ratings)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("valley", [1, 0, 2], 5)
    test("peak", [1, 2, 3, 1], 7)
    test("equal", [2, 2], 2)
    test("empty", [], 0)


main()


# follow-up:
# 1. circular ratings -> start at a minimum and repeat it at the end
# 2. constant space -> sum lengths of increasing and decreasing runs
