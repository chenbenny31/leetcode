# problem:
# LC 6 Zigzag Conversion (Medium)
# write s in a zigzag over numRows rows (down, then diagonally up), read row by row

# clarify:
# numRows = 1 -> s unchanged (handled first)
# numRows >= len of s -> s unchanged
# chars -> any; numRows >= 1 assumed (given)

# design:
# simulate the rows
# walk s; the row idx bounces between 0 and numRows - 1


# T: O(n + numRows), S: O(n + numRows)
def convert(s, num_rows):
    if num_rows == 1 or num_rows >= len(s):
        return s
    rows = [[] for _ in range(num_rows)]
    row = 0
    step = 1
    for ch in s:
        rows[row].append(ch)
        if row == 0:
            step = 1
        elif row == num_rows - 1:
            step = -1
        row += step
    return "".join(["".join(line) for line in rows])


def test(label, s, num_rows, want):
    got = convert(s, num_rows)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("three-rows", 'ABCDEFGHI', 3, 'AEIBDFHCG')
    test("two-rows", 'ABCDE', 2, 'ACEBD')
    test("one-row", 'ABC', 1, 'ABC')
    test("rows-exceed-length", 'AB', 5, 'AB')


main()


# follow-up:
# 1. more rows than chars -> return the original string
# 2. decode -> count visits per row before refilling the original positions
