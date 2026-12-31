# problem:
# LC 953 Verifying an Alien Dictionary
# Check word order using a supplied alphabet

# clarify:
# prefix -> shorter word first

# design:
# letter -> rank, compare each adjacent pair


# T: O(chars), S: O(26)
def is_alien_sorted(words, order):
    rank = {}
    for i in range(len(order)):
        rank[order[i]] = i
    for i in range(len(words) - 1):
        first = words[i]
        second = words[i + 1]
        length = min(len(first), len(second))
        pos = 0
        while pos < length and first[pos] == second[pos]:
            pos += 1
        if pos == length:
            if len(first) > len(second):
                return False
        elif rank[first[pos]] > rank[second[pos]]:
            return False
    return True


def test(label, words, order, want):
    ok = is_alien_sorted(words, order) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    order = 'abcdefghijklmnopqrstuvwxyz'
    test("prefix", ['a', 'ab'], order, True)
    test("reversed", ['z', 'a'], order, False)
    test("long-prefix", ["ab", "a"], order, False)


main()


# follow-up:
# 1. infer alphabet -> topological sort of first mismatches
# 2. related problem -> graphs/must/alien-dictionary.py
