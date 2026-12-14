# 27 · Device Records (Cisco SD-WAN round 1, Easy) — first match + sorted merge
# Each line has device_id, hostname, ip, status. Return the first valid record
# for a requested id, or None. Skip malformed lines.
#
# clarify:
# format -> assume plain comma-separated fields, no quoting, trim outer spaces
# valid -> assume exactly four nonempty fields, no IP or status validation
# ids -> assume case-sensitive strings, including leading zeros
# merge -> assume each input already has unique ids in ascending string order


# ==================== (1) ====================
# One lookup on a stream of lines. Return the four fields as a list.


# core idea: validate before comparing ids, stop at the first match.
# T: O(chars read), S: O(longest line)
def lookup(lines, device_id):
    for line in lines:
        fields = line.split(",")
        if len(fields) != 4:
            continue
        for i in range(4):
            fields[i] = fields[i].strip()
        if "" in fields:
            continue
        if fields[0] == device_id:
            return fields
    return None


# ==================== (2) ====================
# Merge parsed records into a new sorted list. On equal ids keep A's record.


# core idea: take the smaller head, advancing both on a tie.
# T: O(m + n) id comparisons, S: O(1) besides output
def merge_devices(a, b):
    i = 0
    j = 0
    res = []
    while i < len(a) and j < len(b):
        if a[i][0] <= b[j][0]:
            res.append(a[i])
            if a[i][0] == b[j][0]:
                j += 1
            i += 1
        else:
            res.append(b[j])
            j += 1

    while i < len(a):
        res.append(a[i])
        i += 1
    while j < len(b):
        res.append(b[j])
        j += 1
    return res


# ==================== tests ====================


def test(label, lines, device_id, want):
    ok = lookup(lines, device_id) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("missing", [], "a", None)
    test("exact", ["01,r,ip,up", "A,r,ip,up"], "1", None)
    test("case", ["A,r,ip,up"], "a", None)
    test("extra", ["a,r,ip,up,x"], "a", None)
    lines = ["a,r", "a, ,ip,up", " a, r, ip, up\n", "a,s,ip,down"]
    test("first-valid", lines, "a", ["a", "r", "ip", "up"])


main()

# follow-up:
# 1. many lookups -> index the first valid record per id in a dict
# 2. repeated ids within each source -> skip both runs after emitting the winner
# 3. large sorted files -> keep one record per stream and write each result immediately
