// LC 260 Single Number III (Medium) — XOR split by one bit
// the two elements appearing once (others twice), in O(n) time and O(1) space
//
// clarify:
// others -> assumed to appear exactly twice
// output order -> any, the test sorts it
// negatives and INT_MIN -> handled in unsigned

#include <iostream>
#include <string>
#include <vector>
#include <climits>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::sort;

// core idea: XOR of all = a ^ b; its lowest set bit splits a's group from b's
// T: O(n), S: O(1)
vector<int> singleNumber(vector<int>& nums) {
    unsigned both = 0;
    for (int x : nums) { both ^= unsigned(x); }
    unsigned low = both & (0u - both);   // lowest bit where a and b differ
    unsigned a = 0;
    unsigned b = 0;

    for (int x : nums) {
        if (unsigned(x) & low) {
            a ^= unsigned(x);
        } else {
            b ^= unsigned(x);
        }
    }

    return {int(a), int(b)};
}

void test(const string& label, vector<int> nums, const vector<int>& want) {
    vector<int> got = singleNumber(nums);
    sort(got.begin(), got.end());
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {4, 1, 6, 4, 9, 6}, {1, 9});
    test("negative", {-2, 3, 3, 8, 8, 5}, {-2, 5});
    test("int-min", {INT_MIN, 0, 5, 5}, {INT_MIN, 0});
}
