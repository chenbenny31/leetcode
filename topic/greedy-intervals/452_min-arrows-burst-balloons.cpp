// LC 452 Minimum Number of Arrows to Burst Balloons (Medium) — greedy
// an arrow at x bursts every balloon whose [start, end] covers x; min arrows for all
//
// clarify:
// balloons touching at one point -> one arrow bursts both
// coordinates at INT_MIN / INT_MAX -> ok: compared, never subtracted
// empty input -> 0

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <climits>

using std::cout;
using std::string;
using std::vector;
using std::sort;

// core idea: in end order, shoot at the end of the first balloon still unburst
// T: O(n log n), S: O(1)
int findMinArrowShots(vector<vector<int>> points) {
    sort(points.begin(), points.end(),
         [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
    int arrows = 0;
    // x of the latest arrow; starts below every int so the first balloon is shot
    long long shot = LLONG_MIN;

    for (const auto& p : points) {
        if (p[0] > shot) {
            arrows++;
            shot = p[1];
        }
    }

    return arrows;
}

void test(const string& label, const vector<vector<int>>& points, int want) {
    cout << label << (findMinArrowShots(points) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-shared", {{1, 3}, {2, 4}, {5, 6}}, 2);
    test("touching", {{1, 2}, {2, 3}}, 1);
    test("extreme-values", {{-2147483648, 2147483647}, {-2147483648, -2147483648}}, 1);
    test("empty", {}, 0);
}
