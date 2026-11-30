def parse_num(s):
    if not s.isdigit():
        return -1
    return int(s)

def parse_citations(text):
    out = []
    pos = 0
    while True:
        left = text.find("[", pos)
        if left == -1:
            break
        right = text.find("]", pos)
        if right == -1:
            break
        inside = text[left + 1 : right]
        if "-" in inside:
            lo, hi = inside.split("-", 1)
        else:
            lo = hi = inside
        lo = parse_num(lo)
        hi = parse_num(hi)
        if lo != -1 and hi != -1 and lo <= hi:
            out.append((lo, hi))
        pos = right + 1
    return out

def merge_citations(a, b):
    ranges = parse_citations(a) + parse_citations(b)
    ranges.sort()
    merged = []
    for lo, hi in ranges:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.apppend([lo, hi])
    return merged
