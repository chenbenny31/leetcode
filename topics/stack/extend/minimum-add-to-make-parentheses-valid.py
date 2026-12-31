# problem:
# LC 921 Minimum Add to Make Parentheses Valid
# Count minimum insertions for balanced parentheses

# clarify:
# input -> parentheses only

# design:
# count unmatched closing parentheses plus remaining openings


# T: O(n), S: O(1)
def min_add_to_make_valid(s):
    opens = 0
    missing = 0
    for ch in s:
        if ch == "(":
            opens += 1
        elif opens:
            opens -= 1
        else:
            missing += 1
    return opens + missing


def test(label, s, want):
    ok = min_add_to_make_valid(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("missing", '())(', 2)
    test("balanced", '()', 0)


main()


# follow-up:
# 1. construct output -> insert a missing open before each unmatched close
# 2. related problem -> stack/must/valid-parentheses.py
