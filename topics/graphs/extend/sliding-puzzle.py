# problem:
# LC 773 Sliding Puzzle (Hard)
# on a 2 x 3 board a move swaps 0 with an adjacent tile; fewest moves to reach
# [[1,2,3],[4,5,0]], or -1 if impossible

# clarify:
# already solved -> 0
# unreachable (half of all boards) -> -1
# tiles -> 0..5 once each, assumed (given)
# input board -> not changed

# design:
# BFS over board states
# state = board as str; swap 0 with adjacent; visited set


from collections import deque


SWAPS = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]]


# 2 x 3 board, goal 123450; -1 if unsolvable
# T: O(6!), S: O(6!)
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


def test(label, board, want):
    got = sliding_puzzle(board)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("solved", [[1, 2, 3], [4, 5, 0]], 0)
    test("one-move", [[1, 2, 0], [4, 5, 3]], 1)
    test("odd-swap", [[2, 1, 3], [4, 5, 0]], -1)
    test("two-moves", [[1, 2, 3], [0, 4, 5]], 2)


main()


# follow-up:
# 1. larger puzzle -> A* with Manhattan distance
# 2. related problem -> graphs/must/word-ladder.py
