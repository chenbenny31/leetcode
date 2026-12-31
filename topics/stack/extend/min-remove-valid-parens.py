# problem:
# LC 1249 Minimum Remove to Make Valid Parentheses (Medium)
# remove the fewest '(' or ')' so the string becomes valid; return any valid result

# clarify:
# input chars -> lowercase letters and parentheses (LC); '*' is used as the drop mark
# which parens go -> each ')' with no open '(' and each '(' never closed
# nothing survives, e.g. "))((" -> return ""
# several valid answers -> any is accepted; the tests expect the one built here

# design:
# stack of indices
# stack of open idxs, drop the unmatched


# LC 1249: s has letters and ( ); remove the fewest parens so it is valid
# T: O(n), S: O(n)
def min_remove_to_make_valid(s):
    chars = list(s)
    # idxs of the "(" not matched yet
    opens = []
    for i in range(len(chars)):
        if chars[i] == "(":
            opens.append(i)
        elif chars[i] == ")":
            if opens:
                opens.pop()
            else:
                # a ")" with nothing to close
                chars[i] = ""
    # the "(" that were never closed
    for i in opens:
        chars[i] = ""
    return "".join(chars)


def test(label, s, want):
    got = min_remove_to_make_valid(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("extra-close", 'a)b(c)d', 'ab(c)d')
    test("extra-open", '(a(b)', 'a(b)')
    test("all-bad", '))((', '')
    test("already-valid", '(a)b', '(a)b')


main()


# follow-up:
# 1. all minimal outputs -> BFS by deletion count
# 2. related problem -> stack/must/valid-parentheses.py
