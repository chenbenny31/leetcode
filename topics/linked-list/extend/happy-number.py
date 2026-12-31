# problem:
# LC 202 Happy Number
# Does repeated replacement by the sum of squared digits reach one

# clarify:
# input -> positive decimal integer

# design:
# slow / fast on digit-square-sum; meet at != 1 -> False


def square_sum(n):
    total = 0
    while n > 0:
        digit = n % 10
        total += digit * digit
        n //= 10
    return total


# n >= 1; T: O(log n), S: O(1)
# T: O(log(n+1)), S: O(1)
def is_happy(n):
    slow = n
    fast = square_sum(n)
    while slow != fast:
        slow = square_sum(slow)
        fast = square_sum(square_sum(fast))
    return slow == 1


def test(label, n, want):
    ok = is_happy(n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("happy", 19, True)
    test("cycle", 2, False)


main()


# follow-up:
# 1. report cycle -> store first step per visited sum
# 2. related problem -> linked-list/must/list-cycle-ii.py
