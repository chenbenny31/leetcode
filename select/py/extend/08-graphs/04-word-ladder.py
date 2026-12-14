# LC 127 Word Ladder (Hard) — BFS shortest path on an implicit graph
# change begin_word -> end_word one letter at a time; each step must be in word_list;
# return the num of words in the shortest sequence, or 0 if impossible
#
# clarify:
# end_word not in word_list -> 0; begin_word need not be in it
# words -> same len, lowercase only
# answer -> counts words, not changes
# begin_word == end_word -> assume not

from collections import deque

LETTERS = "abcdefghijklmnopqrstuvwxyz"
# pos -> positions the blank can swap with on the 2 x 3 board
SWAPS = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]]


# core idea: BFS by layers; neighbors = one-letter edits still in the dict
# T: O(N * 26 * L^2), S: O(N * L), N words of len L, each lookup O(L)
def ladder_length(begin_word, end_word, word_list):
    # dict words not visited yet
    words = set(word_list)
    if end_word not in words:
        return 0
    # words reached in the cur layer
    q = deque([begin_word])
    words.discard(begin_word)
    steps = 1
    while q:
        for _ in range(len(q)):
            cur = q.popleft()
            if cur == end_word:
                return steps
            chars = list(cur)
            for i in range(len(chars)):
                original = chars[i]
                for letter in LETTERS:
                    chars[i] = letter
                    word = "".join(chars)
                    # remove on push so a word enters the queue only once
                    if word in words:
                        words.remove(word)
                        q.append(word)
                chars[i] = original
        steps += 1
    return 0


# all words of the set one letter away from word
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


# ==================== follow-up 1 ====================
# faster in practice -> bidirectional BFS: expand the smaller frontier until they touch

# same worst case, far fewer words visited. T: O(N * 26 * L^2), S: O(N * L)
def ladder_length_bidirectional(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words:
        return 0
    front = {begin_word}
    back = {end_word}
    words.discard(begin_word)
    words.discard(end_word)
    steps = 1
    while front and back:
        if len(front) > len(back):
            front, back = back, front
        next_front = set()
        for cur in front:
            chars = list(cur)
            for i in range(len(chars)):
                original = chars[i]
                for letter in LETTERS:
                    chars[i] = letter
                    word = "".join(chars)
                    if word in back:
                        return steps + 1
                    if word in words:
                        words.remove(word)
                        next_front.add(word)
                chars[i] = original
        front = next_front
        steps += 1
    return 0


# ==================== follow-up 2 ====================
# all shortest ladders (LC 126) -> parents[nxt] per layer (erase per layer), backtrack

# T: O(N * 26 * L^2 + output), S: O(N * L + output)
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


# ==================== follow-up 3 ====================
# open the lock (LC 752) / genetic mutation (LC 433) -> same BFS on implicit states

# LC 752: 4 wheels, one wheel one step per move, from "0000"; -1 if impossible
# T: O(10^4), S: O(10^4)
def open_lock(deadends, target):
    seen = set(deadends)
    if "0000" in seen:
        return -1
    seen.add("0000")
    q = deque(["0000"])
    moves = 0
    while q:
        for _ in range(len(q)):
            cur = q.popleft()
            if cur == target:
                return moves
            wheels = list(cur)
            for i in range(4):
                original = wheels[i]
                for delta in [1, -1]:
                    wheels[i] = str((int(original) + delta) % 10)
                    nxt = "".join(wheels)
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
                wheels[i] = original
        moves += 1
    return -1


# ==================== follow-up 4 ====================
# sliding puzzle (LC 773) -> state = board as str; swap 0 with adjacent; visited set

# 2 x 3 board, goal 123450; -1 if unsolvable. T: O(6!), S: O(6!)
def sliding_puzzle(board):
    start = ""
    for row in board:
        for val in row:
            start += str(val)
    seen = {start}
    q = deque([start])
    moves = 0
    while q:
        for _ in range(len(q)):
            cur = q.popleft()
            if cur == "123450":
                return moves
            tiles = list(cur)
            blank = 0
            while tiles[blank] != "0":
                blank += 1
            for pos in SWAPS[blank]:
                tiles[blank], tiles[pos] = tiles[pos], tiles[blank]
                nxt = "".join(tiles)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
                tiles[blank], tiles[pos] = tiles[pos], tiles[blank]
        moves += 1
    return -1


# ==================== tests ====================


def test(label, begin_word, end_word, word_list, want):
    ok = ladder_length(begin_word, end_word, word_list) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cat-to-dog", "cat", "dog", ["cot", "cog", "dog"], 4)
    test("one-step", "cat", "cot", ["cot"], 2)
    test("end-missing", "cat", "dog", ["cot", "cog"], 0)
    test("unreachable", "cat", "dog", ["cot", "dog"], 0)


main()

# follow-up:
# 1. faster in practice -> bidirectional BFS: expand the smaller frontier until they touch
# 2. all shortest ladders (LC 126) -> parents[nxt] per layer (erase per layer), backtrack
# 3. open the lock (LC 752) / genetic mutation (LC 433) -> same BFS on implicit states
# 4. sliding puzzle (LC 773) -> state = board as str; swap 0 with adjacent; visited set
# 5. why BFS not DFS -> unweighted edges: BFS reaches a word first by a shortest path
# 6. big alphabet -> bucket words by wildcard pattern ("h*t") instead of trying letters
