# problem:
# LC 1047 Remove All Adjacent Duplicates in String
# Remove equal adjacent pairs until no more remain

# clarify:
# new neighbors -> also cancel

# design:
# pop an equal top and push unmatched chars


# T: O(n), S: O(n)
def remove_duplicates(s):
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


def test(label, s, want):
    ok = remove_duplicates(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cascade", 'abbaca', 'ca')
    test("empty", 'aa', '')


main()


# follow-up:
# 1. remove k copies -> stack of character and count
# 2. related problem -> stack/must/valid-parentheses.py
