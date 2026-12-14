// LC 220 Contains Duplicate III (Hard) — sliding ordered set
// are there i != j with abs(i - j) <= indexDiff and
// abs(nums[i] - nums[j]) <= valueDiff?
//
// clarify:
// indexDiff = 0 -> false, the window stays empty
// valueDiff = 0 -> looks for an equal value inside the window
// large values -> widened to long long before adding valueDiff
// indexDiff, valueDiff -> assumed >= 0

#include <iostream>
#include <vector>
#include <string>
#include <set>

using std::cout;
using std::string;
using std::vector;
using std::set;

// core idea: ordered set of the last indexDiff values; test the first >= x - valueDiff
// T: O(n log k) for k = indexDiff, S: O(k)
bool containsNearbyAlmostDuplicate(const vector<int>& nums, int indexDiff,
                                   int valueDiff) {
    int n = nums.size();
    // values of the last indexDiff elements; a repeat would already have returned true
    set<long long> window;
    for (int i = 0; i < n; i++) {
        long long x = nums[i];
        auto it = window.lower_bound(x - valueDiff);
        if (it != window.end() && *it <= x + valueDiff) { return true; }

        window.insert(x);
        if (i >= indexDiff) { window.erase(nums[i - indexDiff]); }
    }

    return false;
}

void test(const string& label, const vector<int>& nums, int indexDiff, int valueDiff,
          bool want) {
    bool got = containsNearbyAlmostDuplicate(nums, indexDiff, valueDiff);
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("near-in-window", {1, 5, 9, 4}, 2, 1, true);
    test("index-too-far", {1, 5, 9, 1}, 2, 0, false);
    test("negatives", {-3, 3, -2}, 2, 1, true);
    test("no-overflow", {-1000000000, 1000000000}, 1, 1000000000, false);
}

// follow-up:
// 1. O(n) time -> buckets of width valueDiff + 1; check own bucket and both neighbors
