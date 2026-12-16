# 23 · Decode String (LC 394, Medium) — Stack and parsing
# Adapted from select/py/extend/05-stack/05-decode-string.py
# decode k[encoded] = encoded repeated k times; brackets may nest
#
# clarify:
# input valid? -> yes
# digits -> only as repeat cnts, never in text
# multi-digit k -> yes, build num digit by digit
# output len -> can be huge; assume it fits in memory


# core idea: at '[' save (cnt, text so far), start a fresh text; at ']' repeat the cur
# text cnt times and append it to the saved text
# T: O(n + depth * output length) amortized, S: O(n + output length)
def decode_string(s):
    # repeat cnt of each open bracket
    counts = []
    # text built before each open bracket
    prevs = []
    # text inside the innermost open bracket so far (C++: cur += c is amortized O(1))
    cur = ""
    num = 0
    for c in s:
        if "0" <= c <= "9":
            num = num * 10 + int(c)

        elif c == "[":
            counts.append(num)
            prevs.append(cur)
            num = 0
            cur = ""

        elif c == "]":
            outer = prevs.pop()
            cnt = counts.pop()
            for _ in range(cnt):
                outer += cur
            cur = outer

        else:
            cur += c
    return cur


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
# Valid ASCII input, positive repeat counts. Raise ValueError above the limit.


# core idea: do a length-only pass before building any repeated strings.
# T: O(n) validation plus decoding, S: O(depth) validation plus decoding
def decode_bounded(s, limit):
    stack = []
    length = 0
    count = 0
    for c in s:
        if "0" <= c <= "9":
            count = min(limit + 1, count * 10 + int(c))
        elif c == "[":
            stack.append((length, count))
            count = 0
            length = 0
        elif c == "]":
            prefix, repeat = stack.pop()
            length = prefix + length * repeat
        else:
            length += 1
        if length > limit:
            raise ValueError("decoded output exceeds budget")
    return decode_string(s)
