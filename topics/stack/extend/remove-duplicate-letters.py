# problem:
# LC 316 Remove Duplicate Letters (Medium)
# keep each letter of s exactly once; return the lexicographically smallest such
# subsequence

# clarify:
# chars -> lowercase a-z only
# empty s -> return ""
# relative order -> kept, the result is a subsequence of s

# design:
# greedy monotonic stack
# pop larger letters only if they appear later, and skip letters already held


# pop a bigger letter only if it shows up again later
# T: O(n), S: O(1), 26 letters
def remove_duplicate_letters(s):
    # last_pos[c] = last position of c in s
    last_pos = {}
    for i in range(len(s)):
        last_pos[s[i]] = i
    stk = []
    in_stack = set()
    for i in range(len(s)):
        c = s[i]
        if c in in_stack:
            continue
        while stk and stk[-1] > c and last_pos[stk[-1]] > i:
            in_stack.remove(stk.pop())
        stk.append(c)
        in_stack.add(c)
    return "".join(stk)


def test(label, s, want):
    got = remove_duplicate_letters(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", 'bcabc', 'abc')
    test("lc-ex2", 'cbacdcbc', 'acdb')


main()


# follow-up:
# 1. largest result -> reverse the lexicographic stack comparison
# 2. related problem -> stack/must/remove-k-digits.py
