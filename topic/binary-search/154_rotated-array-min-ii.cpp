// LC 154 Find Minimum in Rotated Sorted Array II (Hard) — binary search, shrink on tie
// minimum of a rotated sorted array that may hold dups
//
// clarify:
// dup values -> allowed, a tie only shrinks the range by one
// all equal -> that value, in O(n)
// not rotated -> nums[0]
// empty input -> assumed n >= 1

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: as LC 153; on nums[mid] == nums[hi] drop hi, mid still holds that value
// T: O(n) worst case, O(log n) with few dups, S: O(1)
int findMin(const vector<int>& nums) {
    int n = nums.size();
    int lo = 0;
    int hi = n - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] > nums[hi]) {
            lo = mid + 1;
        } else if (nums[mid] < nums[hi]) {
            hi = mid;
        } else {
            hi--;
        }
    }

    return nums[lo];
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (findMin(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("dups-at-ends", {2, 2, 0, 1, 2}, 0);
    test("min-hidden-by-dups", {3, 3, 1, 3}, 1);
    test("all-equal", {1, 1}, 1);
    test("not-rotated", {1, 3, 5}, 1);
}
