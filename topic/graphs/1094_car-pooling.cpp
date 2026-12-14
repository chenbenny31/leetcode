// LC 1094 Car Pooling (Medium) — difference array
// can all trips [passengers, from, to] be done without exceeding `capacity`?
//
// clarify:
// same stop drop-off and pickup -> drop-off first, the diff nets them
// load exactly at capacity -> allowed
// no trips -> true
// stops -> non-negative, used as array indices

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: +p at from, -p at to; the running sum is the load on board
// T: O(N + S), S: O(S) for N trips and last stop S
bool carPooling(const vector<vector<int>>& trips, int capacity) {
    int last = 0;
    for (const auto& t : trips) { last = max(last, t[2]); }
    vector<int> diff(last + 1, 0);   // diff[s] = change in passengers on board at stop s

    for (const auto& t : trips) {
        diff[t[1]] += t[0];
        diff[t[2]] -= t[0];
    }

    int onboard = 0;
    for (int d : diff) {
        onboard += d;
        if (onboard > capacity) { return false; }
    }

    return true;
}

void test(const string& label, const vector<vector<int>>& trips, int capacity,
          bool want) {
    cout << label << (carPooling(trips, capacity) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("overload", {{2, 1, 5}, {3, 3, 7}}, 4, false);
    test("drop-before-pickup", {{2, 1, 5}, {3, 5, 7}}, 3, true);
    test("no-trips", {}, 1, true);
}
