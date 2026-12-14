// LC 739 Daily Temperatures (Medium) — monotonic stack
// for each day, return how many days until a warmer temperature, or 0
//
// clarify:
// no warmer day later -> 0
// equal temperature -> not warmer
// empty temps -> return {}

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: stack of unresolved days; a warmer day pops every colder one on top
// T: O(n), S: O(n)
vector<int> dailyTemperatures(const vector<int>& temps) {
    int n = temps.size();
    vector<int> wait(n, 0);   // wait[i] = days until warmer than day i, 0 if never
    vector<int> stk;          // days still waiting, temps non-increasing bottom to top

    for (int i = 0; i < n; i++) {
        // day i is the first warmer day for every colder day on top
        while (!stk.empty() && temps[stk.back()] < temps[i]) {
            wait[stk.back()] = i - stk.back();
            stk.pop_back();
        }

        stk.push_back(i);
    }

    return wait;
}

void test(const string& label, const vector<int>& temps, const vector<int>& want) {
    cout << label << (dailyTemperatures(temps) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("mixed", {60, 50, 70, 55, 65}, {2, 1, 0, 1, 0});
    test("decreasing", {90, 60, 30}, {0, 0, 0});
    test("equal", {50, 50}, {0, 0});
    test("empty", {}, {});
}
