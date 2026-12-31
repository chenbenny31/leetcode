# problem:
# LC 753 Cracking the Safe
# Construct a shortest string containing every length-n code over k digits

# clarify:
# overlap -> adjacent codes may share n minus one digits

# design:
# nodes = k^(n-1) prefixes, edges = codes; Euler circuit


# shortest str containing every n-digit code over k digits
# T: O(n*k^n), S: O(n*k^n)
def crack_safe(n, k):
    start = "0" * (n - 1)
    # codes (edges) already used
    seen = set()
    # (node, digit of the edge that led into it)
    stk = [(start, "")]
    # edge digits in post-order
    out = []
    while stk:
        node = stk[-1][0]
        pushed = False
        for d in range(k):
            code = node + str(d)
            if code not in seen:
                seen.add(code)
                nxt = ""
                if n > 1:
                    nxt = code[1:]
                stk.append((nxt, str(d)))
                pushed = True
                break
        if not pushed:
            out.append(stk.pop()[1])
    out.reverse()
    return start + "".join(out)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    s = crack_safe(2, 2)
    test("coverage", len(s) == 5 and len({s[i:i + 2] for i in range(4)}) == 4, True)
    test("single", crack_safe(1, 1), "0")


main()


# follow-up:
# 1. different alphabet -> label each edge with a symbol
# 2. related problem -> advanced-graphs/must/reconstruct-itinerary.py
