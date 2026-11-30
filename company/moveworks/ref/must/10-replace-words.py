# 10 · Replace Words (Moveworks report, Medium) — LC 648, set of roots, shortest prefix
# roots = list of root words; sentence = words split by single spaces. Replace every
# word that starts with a root by the shortest such root; other words stay as they are
#
# clarify:
# several roots fit -> the shortest one
# a root equal to the whole word -> counts as a prefix
# a root inside the word but not at its start -> does not count
# lowercase, single spaces -> yes (LC)


# core idea: roots in a set; try each word's prefixes short to long, first hit wins
# T: O(W * L^2) — W words, L max root len (each slice is O(L)); S: O(total root len)
def replace_words(roots, sentence):
    root_set = set(roots)
    # no root is longer than this, so longer prefixes need no check
    max_len = 0
    for r in roots:
        max_len = max(max_len, len(r))

    out = []
    for word in sentence.split(" "):
        replaced = word
        for size in range(1, min(len(word), max_len) + 1):
            if word[:size] in root_set:
                replaced = word[:size]
                break
        out.append(replaced)
    return " ".join(out)


def test(label, roots, sentence, want):
    ok = replace_words(roots, sentence) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-roots", [], "cat", "cat")
    test("root-is-prefix", ["ca"], "cat", "ca")
    test("shortest-root", ["ca", "c"], "cat", "c")
    test("whole-word-root", ["cat"], "cat", "cat")
    test("not-at-start", ["at"], "cat", "cat")
    test("root-longer-than-word", ["cats"], "cat", "cat")
    test("each-word", ["a"], "ab b ac", "a b a")
    test("lc-example", ["cat", "bat", "rat"], "the cattle was rattled by the battery",
         "the cat was rat by the bat")


main()

# follow-up:
# 1. many roots, long words -> trie of roots; walk each word char by char, stop at the
#    first node marked as a root end: O(total chars)
# 2. longest root instead -> try prefixes from long to short
# 3. roots with uppercase, words mixed case -> lowercase both before the lookup
