// LC 735 Asteroid Collision (Medium) — stack of survivors
// signed asteroids on a line (sign = direction); in a collision the smaller explodes,
// equal sizes both do; return the survivors
//
// clarify:
// which pairs collide -> only a right-mover followed by a left-mover
// equal sizes -> both explode
// zero value -> assumed not to happen
// all destroyed -> return {}

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: a left-mover fights the right-movers on top of the survivor stack
// T: O(n), S: O(n)
vector<int> asteroidCollision(const vector<int>& asteroids) {
    vector<int> stk;   // survivors so far, in order

    for (int a : asteroids) {
        bool alive = true;
        while (alive && a < 0 && !stk.empty() && stk.back() > 0) {
            if (stk.back() < -a) {
                stk.pop_back();
            } else {
                // equal: both explode; bigger top: a explodes
                if (stk.back() == -a) { stk.pop_back(); }
                alive = false;
            }
        }

        if (alive) { stk.push_back(a); }
    }

    return stk;
}

void test(const string& label, const vector<int>& asteroids, const vector<int>& want) {
    cout << label << (asteroidCollision(asteroids) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("cascade", {1, 2, -3}, {-3});
    test("equal-both-explode", {4, -4}, {});
    test("diverging", {-2, -1, 1, 2}, {-2, -1, 1, 2});
    test("bigger-right-survives", {3, -1, -2}, {3});
}
