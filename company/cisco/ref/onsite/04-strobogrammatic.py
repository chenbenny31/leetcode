# Strobogrammatic numbers (Cisco question bank, PracHub 2026-11): LC 246 + LC 247.
# A number is strobogrammatic if it reads the same after a 180-degree rotation.
# Valid pairs: 0-0, 1-1, 6-9, 8-8, 9-6.
# Part 1: is_strobogrammatic(num) for a digit string.
# Part 2: find_strobogrammatic(n) = all n-digit ones, sorted; no leading zero except
# "0" itself when n == 1.
# core idea: pairs map; check from both ends, build from the middle outward.

PAIRS = {"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}


# Two pointers; the middle digit must map to itself. T: O(n), S: O(1).
def is_strobogrammatic(num):
    lo = 0
    hi = len(num) - 1
    while lo <= hi:
        if num[lo] not in PAIRS or PAIRS[num[lo]] != num[hi]:
            return False
        lo += 1
        hi -= 1
    return True


# Wrap every shorter result in a pair; skip a 0 pair only at the outermost layer.
# T: O(5^(n/2) * n), S: same for the output.
def find_strobogrammatic(n):
    def build(m):
        if m == 0:
            return [""]
        if m == 1:
            return ["0", "1", "8"]
        out = []
        for mid in build(m - 2):
            for left in PAIRS:
                if m == n and left == "0":
                    continue
                out.append(left + mid + PAIRS[left])
        return out

    return sorted(build(n))


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("pair-69", is_strobogrammatic("69"), True)
    test("odd-middle-8", is_strobogrammatic("818"), True)
    test("middle-6-fails", is_strobogrammatic("6"), False)
    test("bad-digit", is_strobogrammatic("962"), False)
    test("n1-includes-0", find_strobogrammatic(1), ["0", "1", "8"])
    test("n2-no-leading-0", find_strobogrammatic(2), ["11", "69", "88", "96"])
    test("n3-count", len(find_strobogrammatic(3)), 12)


main()

# follow-up:
# 1. count in a range [low, high] (LC 248) -> build lengths len(low)..len(high), compare
