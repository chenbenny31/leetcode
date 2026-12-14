# LC 165 Compare Version Numbers (Medium) — two pointers, parse revisions
# versions are revisions joined by '.', e.g. "1.2.10"
# return -1 if version1 < version2, 1 if version1 > version2, else 0
#
# clarify:
# revision -> non-negative int, leading zeros allowed ("01" == "1")
# missing revision -> counts as 0
# input valid? -> yes: no empty revision, no other chars
# huge revision -> assume it fits in int (C++); Python ints never overflow


# core idea: walk both strings revision by revision, reading each num with a char loop;
# a finished string contributes 0
# T: O(m + n), S: O(1)
def compare_version(version1, version2):
    # next unread char in version1 / version2
    pos1 = 0
    pos2 = 0
    len1 = len(version1)
    len2 = len(version2)
    while pos1 < len1 or pos2 < len2:
        rev1 = 0
        while pos1 < len1 and version1[pos1] != ".":
            rev1 = rev1 * 10 + int(version1[pos1])
            pos1 += 1
        rev2 = 0
        while pos2 < len2 and version2[pos2] != ".":
            rev2 = rev2 * 10 + int(version2[pos2])
            pos2 += 1
        if rev1 < rev2:
            return -1
        if rev1 > rev2:
            return 1
        # skip the '.' after this revision
        pos1 += 1
        pos2 += 1
    return 0


# ==================== follow-up 1 ====================
# sort a list of versions -> sort by key: revisions as ints, trailing 0s dropped

# C++: sort with a comparator returning compare_version(a, b) < 0
def version_key(version):
    revisions = []
    for part in version.split("."):
        revisions.append(int(part))
    # "3.0.0" and "3" must give the same key
    while revisions and revisions[-1] == 0:
        revisions.pop()
    return revisions


# T: O(k log k * L), S: O(k * L)
def sort_versions(versions):
    return sorted(versions, key=version_key)


# ==================== follow-up 2 ====================
# huge revisions -> drop leading zeros, compare by len, then as strings

# T: O(m + n), S: O(m + n)
def compare_version_huge(version1, version2):
    parts1 = version1.split(".")
    parts2 = version2.split(".")
    for i in range(max(len(parts1), len(parts2))):
        rev1 = ""
        if i < len(parts1):
            rev1 = parts1[i].lstrip("0")
        rev2 = ""
        if i < len(parts2):
            rev2 = parts2[i].lstrip("0")

        # more digits = bigger; same len: digit order is num order
        if len(rev1) != len(rev2):
            if len(rev1) < len(rev2):
                return -1
            return 1
        if rev1 != rev2:
            if rev1 < rev2:
                return -1
            return 1
    return 0


# ==================== tests ====================


def test(label, version1, version2, want):
    ok = compare_version(version1, version2) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("numeric-not-text", "1.2.10", "1.2.9", 1)
    test("missing-is-zero", "3.0.0", "3", 0)
    test("leading-zeros", "2.05", "2.5", 0)
    test("shorter-smaller", "1.2", "1.2.1", -1)


main()

# follow-up:
# 1. sort a list of versions -> sort by key: revisions as ints, trailing 0s dropped
# 2. huge revisions -> drop leading zeros, compare by len, then as strings
