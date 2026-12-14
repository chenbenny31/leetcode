// LC 853 Car Fleet (Medium) — sort by position
// cars drive to target on a one-lane road without passing; a car that catches up joins
// the fleet ahead; count the fleets that reach target
//
// clarify:
// catching up exactly at target -> same fleet
// no cars -> return 0
// positions -> assumed distinct and below target
// speeds -> assumed > 0

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::pair;
using std::sort;

// core idea: from the front car, a later arrival time starts a new fleet
// T: O(n log n), S: O(n)
int carFleet(int target, const vector<int>& position, const vector<int>& speed) {
    int n = position.size();
    vector<pair<int, int>> cars;   // (position, speed)
    for (int i = 0; i < n; i++) { cars.push_back({position[i], speed[i]}); }
    sort(cars.begin(), cars.end(), [](const auto& a, const auto& b) {
        return a.first > b.first;
    });

    int fleets = 0;
    double lead = 0;   // arrival time of the fleet just ahead

    for (const auto& [pos, spd] : cars) {
        double time = (double)(target - pos) / spd;
        if (time > lead) {
            fleets++;
            lead = time;
        }
    }

    return fleets;
}

void test(const string& label, int target, const vector<int>& position,
          const vector<int>& speed, int want) {
    cout << label << (carFleet(target, position, speed) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("rear-catches-up", 10, {6, 8}, {5, 1}, 1);
    test("rear-too-slow", 10, {6, 8}, {3, 2}, 2);
    test("same-arrival-time", 10, {4, 8}, {3, 1}, 1);
    test("no-cars", 10, {}, {}, 0);
}
