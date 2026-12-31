# problem:
# LC 387 First Unique Character in a String
# Return the first index with exactly one occurrence

# clarify:
# no unique character -> -1

# design:
# cnt, then the first position with cnt 1


from collections import defaultdict, deque


# T: O(n), S: O(26)
def first_uniq_char(s):
    counts = defaultdict(int)
    for ch in s:
        counts[ch] += 1
    for i in range(len(s)):
        if counts[s[i]] == 1:
            return i
    return -1


def test(label, s, want):
    ok = first_uniq_char(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("unique", 'aba', 1)
    test("none", 'aa', -1)


main()


# follow-up:
# 1. streaming -> queue candidates and discard repeated heads
# 2. related problem -> design/must/first-unique.py
