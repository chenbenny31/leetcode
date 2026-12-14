// LC 462 Minimum Moves to Equal Array Elements II (Medium) — median
// fewest +1 / -1 moves on single elements to make all elements equal
//
// clarify:
// overflow -> moves and each difference are long long
// even count -> either middle value gives the same total, the upper one is used
// may nums change -> no, it is taken by value
// empty input -> assumed n >= 1

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::abs;
using std::sort;

// core idea: move to the median: any step off it costs at least as much as it saves
// T: O(n log n), S: O(n) for the copy
long long minMoves2(vector<int> nums) {
    int n = nums.size();
    sort(nums.begin(), nums.end());
    int median = nums[n / 2];

    long long moves = 0;
    for (int x : nums) { moves += abs(1LL * x - median); }
    return moves;
}

void test(const string& label, const vector<int>& nums, long long want) {
    cout << label << (minMoves2(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("outlier", {1, 2, 100}, 99);
    test("even-count", {1, 2, 3, 4}, 4);
    test("negatives", {-5, 0, 5}, 10);
    test("single", {7}, 0);
}
