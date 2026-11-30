// 03 · Design Snake Game (game-style DSA, Medium) — LC 353, deque body + set of cells
// width x height grid; the snake starts at (0, 0) with length 1. food = [row, col] list,
// shown one at a time in order. move(dir) with "U" "D" "L" "R" returns the score
// (pieces of food eaten) after the move, or -1 if the game is over
//
// clarify:
// game over -> the head leaves the grid or hits the body
// head into the cell the tail leaves this move -> allowed: the tail moves first
// eating -> the snake grows: its tail stays this move
// food under the snake -> LC says it never happens
// moves after game over -> keep returning -1 (assumption)

#include <iostream>
#include <vector>
#include <string>
#include <deque>
#include <unordered_set>
using std::cout;
using std::string;
using std::vector;
using std::deque;
using std::unordered_set;

class SnakeGame {
    int width;
    int height;
    vector<vector<int>> food;
    // idx of the food shown now
    int nextFood = 0;
    // body cells, head at the front; cell id = row * width + col
    deque<int> body;
    // same cells as body, for O(1) collision checks
    unordered_set<int> cells;
    bool over = false;

public:
    SnakeGame(int w, int h, const vector<vector<int>>& f) : width(w), height(h), food(f) {
        body.push_front(0);
        cells.insert(0);
    }

    // core idea: compute the new head; if it does not eat, drop the tail first; then
    // check the walls and the body, and push the head
    // T: O(1) per move, S: O(len + food)
    int move(const string& dir) {
        if (over) { return -1; }
        int r = body.front() / width;
        int c = body.front() % width;
        if (dir == "U") { r--; }
        if (dir == "D") { r++; }
        if (dir == "L") { c--; }
        if (dir == "R") { c++; }
        if (r < 0 || r >= height || c < 0 || c >= width) {
            over = true;
            return -1;
        }
        bool eats = false;
        if (nextFood < (int)food.size()) {
            eats = food[nextFood][0] == r && food[nextFood][1] == c;
        }
        if (eats) {
            nextFood++;
        } else {
            // the tail leaves before the head arrives, so the head may take its cell
            cells.erase(body.back());
            body.pop_back();
        }
        int head = r * width + c;
        if (cells.count(head)) {
            over = true;
            return -1;
        }
        body.push_front(head);
        cells.insert(head);
        return nextFood;
    }
};

// results of each move, in order
vector<int> play(int w, int h, const vector<vector<int>>& food,
                 const vector<string>& moves) {
    SnakeGame game(w, h, food);
    vector<int> out;
    for (const string& m : moves) { out.push_back(game.move(m)); }
    return out;
}

void test(const string& label, int w, int h, const vector<vector<int>>& food,
          const vector<string>& moves, const vector<int>& want) {
    cout << label << (play(w, h, food, moves) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("step", 2, 1, {}, {"R"}, {0});
    test("wall", 1, 1, {}, {"U"}, {-1});
    test("eat-then-move", 3, 1, {{0, 1}}, {"R", "R"}, {1, 1});
    test("food-in-order", 3, 1, {{0, 2}, {0, 1}}, {"R", "R"}, {0, 1});
    test("eat-two", 2, 2, {{0, 1}, {1, 1}}, {"R", "D"}, {1, 2});
    test("into-leaving-tail", 2, 1, {{0, 1}}, {"R", "L"}, {1, 1});
    test("bite-self", 3, 1, {{0, 1}, {0, 2}}, {"R", "R", "L"}, {1, 2, -1});
    test("stays-over", 2, 1, {}, {"L", "R"}, {-1, -1});
}

// follow-up:
// 1. food appears at random -> pick a random free cell: keep the free cells in a vector
//    + idx map (insert / delete / get-random in O(1))
// 2. obstacles -> a set of blocked cells, checked with the walls
// 3. wrap around the edges -> r = (r + height) % height, c = (c + width) % width
// 4. two snakes -> one body and cell set per snake; a head into either set loses
