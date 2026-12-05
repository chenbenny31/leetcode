# 05 · K-Step Bit Flip With Retention (Cisco phone screen 2026-11, Medium) — cycle skip
# binary str s; run k steps labelled k, k - 1, ..., 1. A step with an odd label keeps
# the leftmost "1", an even label keeps the leftmost "0" (none -> keep the last bit);
# every other bit flips. k up to 1e9: return s after all k steps
# (statement reconstructed from a summary)
#
# clarify:
# "odd / even" -> refers to the step's label, not to a position (confirm)
# none of the wanted bit -> keep the last bit (given)
# k == 0 -> s unchanged
# len of s -> small enough to store the states seen so far


# one step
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


# solution 1: simulate every step; only for small k
# T: O(k * n), S: O(n)
def simulate(s, k):
    for label in range(k, 0, -1):
        s = flip_step(s, label)
    return s


# solution 2: the next state depends only on (str, label parity), so once that pair
# repeats the steps cycle; skip the whole cycles and simulate what is left
# T: O(n * states), S: O(n * states) — states = distinct pairs before the first repeat
def k_step_flip(s, k):
    # seen[(str, parity)] = num of steps done when that pair came up
    seen = {}
    done = 0
    while done < k:
        label = k - done
        key = (s, label % 2)
        if key in seen:
            # both ends have the same parity, so the cycle len is even
            cycle = done - seen[key]
            rest = (k - done) % cycle
            # rest has the parity of label, so labels rest..1 flip the same way
            return simulate(s, rest)
        seen[key] = done
        s = flip_step(s, label)
        done += 1
    return s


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
# 1. why parity is in the key -> the same str steps differently at odd and even labels
# 2. huge n -> store hash(s) in the key, confirm a match with a direct compare
# 3. n up to 60 -> keep s as an int, flip = s ^ mask with the kept bit cleared in mask
