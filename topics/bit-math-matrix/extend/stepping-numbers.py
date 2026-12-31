# problem:
# LC 1215 Stepping Numbers
# List numbers whose adjacent decimal digits differ by one

# clarify:
# range -> inclusive

# design:
# extend each number with adjacent digits in BFS order up to the upper bound


# T: O(V), S: O(V) for V stepping numbers up to high
def stepping_numbers(low, high):
    out = []
    if low == 0:
        out.append(0)
    q = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    pos = 0
    # BFS order is increasing order
    while pos < len(q):
        num = q[pos]
        pos += 1
        if num > high:
            break
        if num >= low:
            out.append(num)
        last = num % 10
        if last > 0:
            q.append(num * 10 + last - 1)
        if last < 9:
            q.append(num * 10 + last + 1)
    return out


def test(label, low, high, want):
    ok = stepping_numbers(low, high) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("teens", 10, 13, [10, 12])
    test("single-digit", 1, 2, [1, 2])
    test("zero", 0, 1, [0, 1])


main()


# follow-up:
# 1. fixed difference k -> extend by last digit plus or minus k
# 2. related problem -> bit-math-matrix/must/numbers-same-consecutive-differences.py
