# 05 · K-Step Bit Flip With Retention (Cisco phone screen 2026-11, Medium)
# Run steps labeled k down to 1. Keep the leftmost 1 on an odd label, the leftmost
# 0 on an even label, or the last bit if none matches. Flip every other bit.
#
# clarify:
# statement reconstructed -> confirm the rule uses the descending step label
# k can be large -> skip repeating states
# k = 0 or empty input -> return the original str


# O(len(bits)) per step.
def flip_step(bits, label):
    wanted = "0"
    if label % 2 == 1:
        wanted = "1"
    keep = bits.find(wanted)
    if keep == -1:
        keep = len(bits) - 1

    result = list(bits)
    for index, bit in enumerate(bits):
        if index == keep:
            continue
        if bit == "0":
            result[index] = "1"
        else:
            result[index] = "0"
    return "".join(result)


def simulate(bits, steps):
    for label in range(steps, 0, -1):
        bits = flip_step(bits, label)
    return bits


# core idea: equal (bits, label parity) states lead to the same future states
# T: O(n * S), S: O(n * S), where S is the num of distinct states visited
def k_step_flip(bits, steps):
    if not bits:
        return bits
    # seen[(bits, parity)] is the previous label for this state.
    seen = {}
    while steps > 0:
        state = (bits, steps % 2)
        if state in seen:
            period = seen[state] - steps
            # The period is even, so reducing the label preserves the step rule.
            return simulate(bits, steps % period)
        seen[state] = steps
        bits = flip_step(bits, steps)
        steps -= 1
    return bits


def test(label, bits, steps, want):
    print(label, "PASS" if k_step_flip(bits, steps) == want else "FAIL")


def main():
    test("one-odd-step", "0101", 1, "1110")
    test("none-keeps-last", "0000", 1, "1110")
    test("even", "1011", 2, simulate("1011", 2))
    test("skip-odd", "0110100", 1001, simulate("0110100", 1001))
    test("skip-even", "1011", 1000, simulate("1011", 1000))
    test("zero-steps", "101", 0, "101")
    test("empty", "", 10**9, "")


main()

# follow-up:
# 1. bounded small k -> simulate each step
# 2. kept bit reaches the end -> its position stays fixed and the cycle has period 2
