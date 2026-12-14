// LC 219 Contains Duplicate II (Easy) — hash map value -> last idx
// true if two equal values sit at idx i != j with |i - j| <= k
//
// clarify:
// k = 0 -> false, the two idx must differ
// distance exactly k -> counts
// k larger than n -> ok, same code

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;

// core idea: the closest earlier equal value is the last one, so keep only that idx
// T: O(n), S: O(n)
bool containsNearbyDuplicate(const vector<int>& nums, int k) {
    // value -> idx of its latest occurrence
    unordered_map<int, int> last;
    int n = nums.size();
    for (int i = 0; i < n; i++) {
        auto it = last.find(nums[i]);
        if (it != last.end() && i - it->second <= k) { return true; }
        last[nums[i]] = i;
    }
    return false;
}

void test(const string& label, const vector<int>& nums, int k, bool want) {
    cout << label << (containsNearbyDuplicate(nums, k) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("exactly-k", {1, 2, 3, 1}, 3, true);
    test("too-far", {1, 2, 3, 1}, 2, false);
    test("later-pair-closer", {1, 0, 1, 1}, 1, true);
    test("k-zero", {5, 5}, 0, false);
    return 0;
}

// follow-up:
// 1. O(k) space -> hash set of the last k values; erase nums[i - k] as i moves
