# problem:
# LC 126 Word Ladder II
# Return all shortest word ladders changing one letter per step

# clarify:
# end word -> must be in the dictionary

# design:
# parents[nxt] per layer (erase per layer), backtrack


LETTERS = "abcdefghijklmnopqrstuvwxyz"


def one_letter_neighbors(word, words):
    out = []
    chars = list(word)
    for i in range(len(chars)):
        original = chars[i]
        for letter in LETTERS:
            if letter == original:
                continue
            chars[i] = letter
            nxt = "".join(chars)
            if nxt in words:
                out.append(nxt)
        chars[i] = original
    return out


# T: O(26*N*L^2+output), S: O(N*L^2+output)
def find_ladders(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words:
        return []
    words.discard(begin_word)
    # parents[word] = words of the previous layer that lead to it
    parents = {}
    layer = [begin_word]
    while layer and end_word not in parents:
        next_layer = []
        for cur in layer:
            for nxt in one_letter_neighbors(cur, words):
                if nxt not in parents:
                    parents[nxt] = []
                    next_layer.append(nxt)
                parents[nxt].append(cur)
        # erase after the whole layer, so a word keeps every parent of that layer
        for word in next_layer:
            words.remove(word)
        layer = next_layer

    res = []
    # ladder built backwards from end_word
    path = [end_word]

    def backtrack(word):
        if word == begin_word:
            res.append(path[::-1])
            return
        for prev in parents[word]:
            path.append(prev)
            backtrack(prev)
            path.pop()

    if end_word in parents:
        backtrack(end_word)
    return res


def test(label, begin_word, end_word, word_list, want):
    ok = find_ladders(begin_word, end_word, word_list) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("direct", 'a', 'c', ['c'], [['a', 'c']])
    test("missing", 'a', 'c', ['b'], [])


main()


# follow-up:
# 1. length only -> stop BFS at the target layer
# 2. related problem -> graphs/must/word-ladder.py
