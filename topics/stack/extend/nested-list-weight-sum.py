# problem:
# LC 339 Nested List Weight Sum
# Sum integers in a serialized nested list weighted by depth

# clarify:
# outer list -> depth one

# design:
# char loop: track depth, add num * depth


# T: O(n), S: O(1)
def depth_sum_text(s):
    total = 0
    depth = 0
    num = 0
    sign = 1
    for c in s:
        if "0" <= c <= "9":
            num = num * 10 + int(c)
        elif c == "-":
            sign = -1
        elif c == "[" or c == "]" or c == ",":
            # a num ends here (num = 0 if there was none)
            total += sign * num * depth
            num = 0
            sign = 1
            if c == "[":
                depth += 1
            elif c == "]":
                depth -= 1
    return total


def test(label, s, want):
    ok = depth_sum_text(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("nested", '[[2],-3]', 1)
    test("empty", '[]', 0)


main()


# follow-up:
# 1. inverse weights -> accumulate level sums from the root
# 2. related problem -> stack/must/decode-string.py
