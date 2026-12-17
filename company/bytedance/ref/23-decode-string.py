# 23 · Decode String (LC 394, Medium) — recursive parsing
# Adapted from select/py/extend/05-stack/05-decode-string.py
# decode k[encoded] = encoded repeated k times; brackets may nest
#
# clarify:
# input valid? -> yes
# digits -> only as repeat cnts, never in text
# multi-digit k -> yes, build num digit by digit
# output len -> can be huge; assume it fits in memory
# deep nesting -> use the iterative follow-up to avoid Python's recursion limit


# T: O(n + dL), S: O(n + L)  # depth d, decoded length L
# core idea: each call decodes one bracket level and returns the next unread index.
def decode_string(s):
    def parse(i):
        cur = []
        count = 0
        while i < len(s):
            ch = s[i]
            i += 1
            if ch == "]":
                break  # i now points just past this level
            if "0" <= ch <= "9":
                count = count * 10 + int(ch)
            elif ch == "[":
                # Resume the outer level after the matching bracket.
                inner, i = parse(i)
                for _ in range(count):
                    for letter in inner:
                        cur.append(letter)
                count = 0
            else:
                cur.append(ch)
        return cur, i

    text, _ = parse(0)
    return "".join(text)


# ==================== tests ====================


def test(label, s, want):
    ok = decode_string(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("flat", "2[ab]c", "ababc")
    test("nested", "2[a2[b]]", "abbabb")
    test("multi-digit", "10[a]", "aaaaaaaaaa")
    test("text-around", "x2[y]z", "xyyz")


main()


# ==================== follow-up 1 ====================
# Deep nesting -> store each unfinished level on a stack.


# T: O(n + dL), S: O(n + L)  # depth d, decoded length L
# core idea: each open bracket saves the outer text and its repeat count together.
def decode_iterative(s):
    stk = []
    cur = []
    count = 0
    for ch in s:
        if "0" <= ch <= "9":
            count = count * 10 + int(ch)
        elif ch == "[":
            stk.append((cur, count))
            cur = []
            count = 0
        elif ch == "]":
            outer, repeat = stk.pop()
            for _ in range(repeat):
                for letter in cur:
                    outer.append(letter)
            cur = outer
        else:
            cur.append(ch)
    return "".join(cur)


# ==================== follow-up 2 ====================
# Valid ASCII input, positive repeat counts. Raise ValueError above the limit.


# T: O(n), S: O(d)  # validation only, then decode as above
# core idea: do a length-only pass before building any repeated strings.
def decode_bounded(s, limit):
    stk = []
    length = 0
    count = 0
    for ch in s:
        if "0" <= ch <= "9":
            # Cap the count before a long digit sequence can grow too large.
            count = min(limit + 1, count * 10 + int(ch))
        elif ch == "[":
            stk.append((length, count))
            count = 0
            length = 0
        elif ch == "]":
            outer_len, repeat = stk.pop()
            length = outer_len + length * repeat
        else:
            length += 1
        if length > limit:
            raise ValueError("decoded output exceeds budget")
    # Only allocate output after every nested expansion fits.
    return decode_iterative(s)
