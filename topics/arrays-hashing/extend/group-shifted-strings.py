# problem:
# LC 249 Group Shifted Strings
# Group lowercase words related by a uniform cyclic letter shift

# clarify:
# wrap -> z shifts to a

# design:
# normalize each letter relative to the first one


from collections import defaultdict


# T: O(chars), S: O(chars)
def group_strings(strings):
    groups = defaultdict(list)
    for word in strings:
        key = []
        for ch in word:
            key.append((ord(ch) - ord(word[0])) % 26)
        groups[tuple(key)].append(word)
    return list(groups.values())


def test(label, strings, want):
    ok = len(group_strings(strings)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("groups", ['ab', 'bc', 'ac'], 2)
    test("wrap", ['za', 'ab'], 1)


main()


# follow-up:
# 1. stream input -> append to the matching normalized bucket
# 2. related problem -> arrays-hashing/must/group-anagrams.py
