# 03 · Design Snake Game (game-style DSA, Medium) — LC 353, deque body + set of cells
# width x height grid; the snake starts at (0, 0) with len 1. food = [row, col] list,
# shown one at a time in order. move(d) with "U" "D" "L" "R" returns the score (pieces
# of food eaten) after the move, or -1 if the game is over
#
# clarify:
# game over -> the head leaves the grid or hits the body
# head into the cell the tail leaves this move -> allowed: the tail moves first
# eating -> the snake grows: its tail stays this move
# food under the snake -> LC says it never happens
# moves after game over -> keep returning -1 (assumption)

from collections import deque


# core idea: new head; if it does not eat, drop the tail first; then check walls and body
# T: O(1) per move, S: O(len + food)
class SnakeGame:
    def __init__(self, width, height, food):
        self.width = width
        self.height = height
        self.food = food
        # idx of the food shown now = pieces eaten so far
        self.next_food = 0
        # body cells as (row, col), head at the left end
        self.body = deque([(0, 0)])
        # same cells as body, for O(1) collision checks
        self.cells = {(0, 0)}
        self.over = False

    def move(self, d):
        if self.over:
            return -1
        r, c = self.body[0]
        if d == "U":
            r -= 1
        elif d == "D":
            r += 1
        elif d == "L":
            c -= 1
        else:
            c += 1

        if r < 0 or r >= self.height or c < 0 or c >= self.width:
            self.over = True
            return -1

        eats = False
        if self.next_food < len(self.food):
            target = self.food[self.next_food]
            eats = target[0] == r and target[1] == c
        if eats:
            self.next_food += 1
        else:
            # the tail leaves before the head arrives, so the head may take its cell
            tail = self.body.pop()
            self.cells.remove(tail)

        if (r, c) in self.cells:
            self.over = True
            return -1
        self.body.appendleft((r, c))
        self.cells.add((r, c))
        return self.next_food


# results of each move, in order
def play(width, height, food, moves):
    game = SnakeGame(width, height, food)
    out = []
    for d in moves:
        out.append(game.move(d))
    return out


def test(label, width, height, food, moves, want):
    ok = play(width, height, food, moves) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("step", 2, 1, [], ["R"], [0])
    test("wall", 1, 1, [], ["U"], [-1])
    test("eat-then-move", 3, 1, [[0, 1]], ["R", "R"], [1, 1])
    test("food-in-order", 3, 1, [[0, 2], [0, 1]], ["R", "R"], [0, 1])
    test("eat-two", 2, 2, [[0, 1], [1, 1]], ["R", "D"], [1, 2])
    test("into-leaving-tail", 2, 1, [[0, 1]], ["R", "L"], [1, 1])
    test("bite-self", 3, 1, [[0, 1], [0, 2]], ["R", "R", "L"], [1, 2, -1])
    test("stays-over", 2, 1, [], ["L", "R"], [-1, -1])


main()

# follow-up:
# 1. food at a random free cell -> free cells in a list + cell -> idx dict, swap-remove
# 2. obstacles -> a set of blocked cells, checked with the walls
# 3. wrap around the edges -> r = (r + height) % height, c = (c + width) % width
# 4. two snakes -> one body and cell set per snake; a head into either set loses
