# problem:
# LC 1291 Sequential Digits
# List numbers whose digits increase by one from left to right

# clarify:
# range -> inclusive

# design:
# start 1..9, append last + 1 while last < 9


# T: O(1), S: O(1)
def sequential_digits(low, high):
    out = []
    q = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    pos = 0
    while pos < len(q):
        num = q[pos]
        pos += 1
        if low <= num <= high:
            out.append(num)
        last = num % 10
        if last < 9:
            q.append(num * 10 + last + 1)
    return out


def test(label, low, high, want):
    ok = sequential_digits(low, high) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("range", 100, 250, [123, 234])
    test("none", 10, 11, [])


main()


# follow-up:
# 1. other bases -> enumerate runs in that digit alphabet
# 2. related problem -> bit-math-matrix/must/numbers-same-consecutive-differences.py
