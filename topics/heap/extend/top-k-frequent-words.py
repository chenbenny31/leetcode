# problem:
# LC 692 Top K Frequent Words
# Return k words in decreasing frequency order

# clarify:
# tie -> lexicographically smaller first

# design:
# sort by (-c, word), take the first k


# LC 692: most frequent first, ties by word ascending; sort the distinct words by
# (-count, word) and take the first k
# heap needs a comparator that keeps the worse word on top (C++: priority_queue + cmp)
# T: O(n*log(n)), S: O(n)
def top_k_words(words, k):
    # count[w] = num of times w appears
    count = {}
    for w in words:
        count[w] = count.get(w, 0) + 1
    order = sorted(count, key=lambda w: (-count[w], w))
    return order[:k]


def test(label, words, k, want):
    ok = top_k_words(words, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("frequency", ['b', 'a', 'a'], 1, ['a'])
    test("tie", ['b', 'a'], 2, ['a', 'b'])


main()


# follow-up:
# 1. large vocabulary -> bounded min-heap with reversed tie order
# 2. related problem -> heap/must/top-k-frequent.py
