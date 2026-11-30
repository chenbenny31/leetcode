// 11 · Robot Bounded In Circle (grid simulation, Medium) — LC 1041, direction vectors
// a robot at (0, 0) faces north. 'G' = one step forward, 'L' / 'R' = turn 90 degrees.
// The instructions repeat forever. Return true if the robot stays inside some circle
//
// clarify:
// key fact -> after one pass it is either back at (0, 0), or facing another way and 4
//   passes bring it back; only "moved and still facing north" escapes
// empty instructions -> it never moves, so true

#include <iostream>
#include <string>
using std::cout;
using std::string;

// core idea: run the instructions once; bounded iff back home or the direction changed
// T: O(len), S: O(1)
bool isRobotBounded(const string& instructions) {
    // step for direction d: north, east, south, west (clockwise)
    int dx[4] = {0, 1, 0, -1};
    int dy[4] = {1, 0, -1, 0};
    int x = 0;
    int y = 0;
    int d = 0;
    for (char ch : instructions) {
        if (ch == 'G') {
            x += dx[d];
            y += dy[d];
        }
        if (ch == 'R') { d = (d + 1) % 4; }
        if (ch == 'L') { d = (d + 3) % 4; }
    }
    return (x == 0 && y == 0) || d != 0;
}

void test(const string& label, const string& instructions, bool want) {
    cout << label << (isRobotBounded(instructions) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("empty", "", true);
    test("straight", "G", false);
    test("turn-only", "L", true);
    test("back-home", "GGLLGG", true);
    test("turned-left", "GL", true);
    test("turned-right", "GR", true);
    test("full-turn-not-home", "GLLLL", false);
}

// follow-up:
// 1. obstacles (LC 874) -> set of blocked cells; stop a 'G' before a blocked cell
// 2. where is it after k repeats -> one pass gives (dx, dy, turn); 4 passes are a
//    full loop, so simulate k % 4 passes only
