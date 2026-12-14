# 05 · K-Step Bit Flip With Retention (Cisco phone screen 2026-11, Medium) — parity
# binary str s; run k steps labelled k, k - 1, ..., 1. A step with an odd label keeps
# the leftmost "1", an even label keeps the leftmost "0" (none -> keep the last bit);
# every other bit flips. k up to 1e9: return s after all k steps
#
# clarify:
# "odd / even" -> refers to the step's label, not to a position (confirm)
# none of the wanted bit -> keep the last bit (given)
# k == 0 -> s unchanged
# len of s -> up to 10^4


# core idea: simulate one step for the small-input reference
# T: O(n), S: O(n)
def flip_step(s, label):
    if label % 2 == 1:
        want = "1"
    else:
        want = "0"
    keep = s.find(want)
    if keep == -1:
        keep = len(s) - 1

    out = []
    for i in range(len(s)):
        if i == keep:
            out.append(s[i])
        elif s[i] == "0":
            out.append("1")
        else:
            out.append("0")
    return "".join(out)


# core idea: simulate every step for small k
# T: O(k * n), S: O(n)
def simulate(s, k):
    for label in range(k, 0, -1):
        s = flip_step(s, label)
    return s


# core idea: each flip changes both the bit and the next wanted bit, so a match
# stays a match until kept. Only the last position can be kept more than once.
# T: O(n), S: O(n) for the output buffer
def kStepBitFlip(s, k):
    if not s:
        return s
    want = str(k % 2)
    out = list(s)
    kept = 0
    for i in range(len(s) - 1):
        flips = k
        if s[i] == want and kept < k:
            kept += 1
            flips -= 1
        if flips % 2:
            out[i] = "1" if s[i] == "0" else "0"

    # The last bit flips only when a different bit was kept.
    if kept % 2:
        out[-1] = "1" if s[-1] == "0" else "0"
    return "".join(out)


k_step_flip = kStepBitFlip


def test(label, s, k, want):
    ok = k_step_flip(s, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("zero-steps", "0101", 0, "0101")
    test("odd-keeps-first-one", "0101", 1, "1110")
    test("even-then-odd", "10", 2, "10")
    test("none-keeps-last", "0000", 1, "1110")
    test("one-bit", "1", 5, "1")
    test("big-k-odd", "0110100", 1001, simulate("0110100", 1001))
    test("big-k-even", "1011", 1000, simulate("1011", 1000))


main()

# follow-up:
# 1. huge decimal k -> track parity and cap the num of keeps before the last at n
# 2. rightmost match, fallback first -> scan backward and handle index 0 last
