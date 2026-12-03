"""
w x h grid; snake starts at (0, 0) with len 1, food = [r, c] list
show one at a time in order, move(d) with UDLR/return the score (pieces of food eaten) or -1 if over

clarify:
    head into tail cell ?
    eating -> snake grows, tails stay
    no food overlap at the beginning
"""

from collections import deque

class SnakeGame:
    def __init__(self, w, h, food):
        self.w = w
        self.h = h
        self.food = food
        self.next_food = 0
        self.body = deque([(0, 0)])  # body cells as (r, c), head at left end
        self.cells = {(0, 0)}  # cells as body for O(1) lookup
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
        elif d == "R":
            c += 1
        else:
            return -1

        if r < 0 or r >= self.h or c < 0 or c >= self.w:
            self.over = True
            return -1

        eats = False
        if self.next_food < len(self.food):
            target = self.food[self.next_food]
            eats = (target[0] == r and target[1] == c)

        if eats:
            self.next_food += 1
        else:
            # the tail leaves first before head arrive
            tail = self.body.pop()
            self.cells.remove(tail)

        if (r, c) in self.cells:
            self.over = True
            return -1
        self.body.appendleft((r, c))
        self.cells.add((r, c))
        return self.next_food

def play(w, h, food, moves):
    game = SnakeGame(w, h, food)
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

# food at random free cell: idx-dict, swap-remove
# obstacles
# wrap around edges -> r=(r+h)%h, c=(c+w)%w
# two snakes -> body and cell per snake
