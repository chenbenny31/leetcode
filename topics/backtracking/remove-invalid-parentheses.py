# problem:
# LC 301 Remove Invalid Parentheses (Hard)
# remove the min num of parentheses to make s valid; return all distinct results

# clarify:
# letters -> never removed
# s already valid -> {s}
# no paren can be kept -> {""}, not {}
# output order -> any; results are distinct (a hash set per level)

# design:
# BFS by removals
# remove one parenthesis per BFS level and stop at the first valid level


# T: O(n^2 * 2^n), S: O(n * 2^n)
def remove_invalid_parentheses(s):

    def valid(text):
        balance = 0
        for ch in text:
            if ch == "(":
                balance += 1
            elif ch == ")":
                balance -= 1
            if balance < 0:
                return False
        return balance == 0
    level = {s}
    while level:
        res = [text for text in level if valid(text)]
        if res:
            return res
        nxt = set()
        for text in level:
            for i, ch in enumerate(text):
                if ch in "()":
                    nxt.add(text[:i] + text[i + 1:])
        level = nxt


def test(label, s, want):
    got = remove_invalid_parentheses(s)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("duplicates-collapse", '())', ['()'])
    test("two-answers", '()())', ['(())', '()()'])
    test("already-valid", '(a)', ['(a)'])
    test("all-removed", '))', [''])


main()


# follow-up:
# 1. one answer -> remove unmatched parentheses with a stack
# 2. low memory -> DFS with remaining removal budgets
