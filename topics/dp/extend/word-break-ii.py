# problem:
# LC 140 Word Break II (Hard)
# return every sentence made by inserting spaces into s so that each word is in
# wordDict, in any order

# clarify:
# word reuse -> allowed
# no split -> empty list
# empty s -> {""}
# dict words -> non-empty and distinct (LC), an empty word would recurse forever
# output size -> can be exponential in len(s)

# design:
# memoized DFS
# backtracking; memo start -> the sentences of s[start:]


# T: O(n * W * L + output), S: O(output)
def word_break_sentences(s, word_dict):
    n = len(s)
    words = set(word_dict)
    memo = {}

    def dfs(start):
        if start in memo:
            return memo[start]
        result = []
        for end in range(start + 1, n + 1):
            word = s[start:end]
            if word not in words:
                continue
            if end == n:
                result.append(word)
            else:
                for rest in dfs(end):
                    result.append(word + " " + rest)
        memo[start] = result
        return result

    return dfs(0)


def test(label, s, word_dict, want):
    got = word_break_sentences(s, word_dict)
    ok = sorted(got) == sorted(want)
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-ways", 'catsdog', ['cat', 'cats', 'dog', 'sdog'], ['cat sdog', 'cats dog'])
    test("reuse", 'aaa', ['a', 'aa'], ['a a a', 'a aa', 'aa a'])
    test("none", 'ab', ['a'], [])


main()


# follow-up:
# 1. feasibility only -> memoize a boolean per suffix
# 2. related problem -> dp/must/word-break.py
