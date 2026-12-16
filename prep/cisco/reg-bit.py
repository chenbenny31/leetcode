def set_bit(reg, idx):
    return reg | (1 << idx)

def clear_bit(reg, idx):
    return reg & ~(1 << idx)

def toggle_bit(reg, idx):
    return reg ^ (1 << idx)

def test_bit(reg, idx):
    bit = (reg >> idx) & 1
    return bit == 1

def count_bits(value):
    count = 0
    while value != 0:
        value &= value - 1  # drop the lowest 1
        count += 1
    return count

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

def kStepBitFlip(s, k):
    if not s:
        return s
    want = str(k % 2)
    out = list(s)
    keep = 0
    for i in range(len(s) - 1):
        flips = k
        if s[i] == want and keep < k:
            keep += 1
            flips -= 1
        if flips % 2:
            out[i] = "1" if s[i] == "0" else "0"
    if keep % 2:
        out[-1] = "1" if s[-1] == "0" else "0"
    return "".join(out)
