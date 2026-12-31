# problem:
# LC 1044 Longest Duplicate Substring (Hard)
# return any longest substring of s that occurs at least twice (occurrences may
# overlap), or "" if there is none

# clarify:
# no repeated char -> return ""
# chars -> lowercase a-z
# overlapping occurrences -> counted, "aaaa" gives "aaa"
# hash collision -> matches are not verified; mod 2^61 - 1 makes one very unlikely

# design:
# binary search on len + rolling hash
# binary search on len; roll hash, repeats in a dict


BASE = 131


MASK = (1 << 64) - 1


# pos of the first len-size window seen before, -1 if none
# T: O(n) expected, S: O(n)
def find_dup(s, size):
    top = 1
    for _ in range(1, size):
        top = (top * BASE) & MASK
    window = 0
    for i in range(size):
        window = (window * BASE + ord(s[i])) & MASK

    # hash -> starts of the windows with that hash
    seen = {}
    n = len(s)
    for start in range(n - size + 1):
        if window not in seen:
            seen[window] = []
        for prev in seen[window]:
            # a real compare, so a collision cannot give a wrong answer
            if s[prev:prev + size] == s[start:start + size]:
                return start
        seen[window].append(start)
        if start + size < n:
            window = (window - ord(s[start]) * top) & MASK
            window = (window * BASE + ord(s[start + size])) & MASK
    return -1


# T: O(n log n) expected, S: O(n)
def longest_dup_substring(s):
    # a repeated len-k substring implies a repeated len-(k-1) one: search the last
    # feasible len in [1, n)
    lo = 1
    hi = len(s)
    best = ""
    while lo < hi:
        mid = (lo + hi) // 2
        start = find_dup(s, mid)
        if start != -1:
            best = s[start:start + mid]
            lo = mid + 1
        else:
            hi = mid
    return best


def test(label, s, want):
    got = longest_dup_substring(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("inner-repeat", 'xabcyabc', 'abc')
    test("all-distinct", 'abcd', '')
    test("overlap", 'aaaa', 'aaa')
    test("single-char", 'a', '')


main()


# follow-up:
# 1. deterministic alternative -> compare adjacent sorted suffixes
# 2. related problem -> arrays-hashing/must/find-first-occurrence.py
