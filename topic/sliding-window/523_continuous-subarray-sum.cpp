// LC 523 Continuous Subarray Sum (Medium) — prefix sum remainders
// true if some subarray of len >= 2 has a sum that is a multiple of k
//
// clarify:
// nums non-negative, k >= 1 -> yes, % stays non-negative
// sum 0 counts? -> yes, 0 is a multiple of k
// overflow -> only the remainder is kept; assume remainder + num fits in int

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;

// core idea: two prefixes with the same remainder mod k differ by a multiple of k
// T: O(n), S: O(min(n, k))
bool checkSubarraySum(const vector<int>& nums, int k) {
    // remainder -> smallest prefix len with it; the empty prefix has len 0
    unordered_map<int, int> firstLen{{0, 0}};
    int remainder = 0;
    int n = nums.size();
    for (int i = 0; i < n; i++) {
        remainder = (remainder + nums[i]) % k;
        auto it = firstLen.find(remainder);
        if (it == firstLen.end()) {
            // keep the first one only: it gives the longest subarray later
            firstLen[remainder] = i + 1;
        } else if (i + 1 - it->second >= 2) {
            return true;
        }
    }
    return false;
}

void test(const string& label, const vector<int>& nums, int k, bool want) {
    cout << label << (checkSubarraySum(nums, k) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("inner-pair", {23, 2, 4, 6}, 6, true);
    test("len-one-only", {6, 1}, 6, false);
    test("two-zeros", {0, 0}, 5, true);
    test("from-start", {1, 4}, 5, true);
    return 0;
}

// follow-up:
// 1. cnt subarrays with sum divisible by k -> map remainder -> cnt, add it on each hit
