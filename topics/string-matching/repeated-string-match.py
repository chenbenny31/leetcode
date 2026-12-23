# problem:
# LC 686 Repeated String Match (Medium)
# return the fewest times a must be repeated so that b is a substring of the result,
# or -1

# clarify:
# b already inside a -> return 1
# b impossible, e.g. a char not in a -> return -1
# empty a -> assumed not to happen (the repeat loop would not end)

# design:
# repeat until b is covered
# repeat a until it covers b, try once more with one extra copy, then give up


# T: O((m + n) * n) naive search upper bound, S: O(m + n)
def repeated_string_match(a, b):
    if not b:
        return 0
    if not a:
        return -1
    count = (len(b) + len(a) - 1) // len(a)
    if b in a * count:
        return count
    if b in a * (count + 1):
        return count + 1
    return -1


def test(label, a, b, want):
    got = repeated_string_match(a, b)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wrap-around", 'abc', 'cabcabca', 4)
    test("already-inside", 'abcd', 'bc', 1)
    test("absent-char", 'abc', 'abd', -1)
    test("exact", 'ab', 'abab', 2)
    test("empty-target", "a", "", 0)
    test("empty-source", "", "abc", -1)
    test("extra-copy", "ab", "ba", 2)


main()


# follow-up:
# 1. linear search -> KMP over a virtual repeated string
# 2. return offset -> record the first matching start modulo len(a)
