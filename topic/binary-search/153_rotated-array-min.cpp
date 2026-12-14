// LC 153 Find Minimum in Rotated Sorted Array (Medium) — binary search vs nums[hi]
// minimum of a rotated sorted array, in O(log n)
//
// clarify:
// dup values -> assumed none (see LC 154)
// not rotated -> nums[0]
// empty input -> assumed n >= 1

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: nums[mid] > nums[hi] -> min is right of mid, else at or left
// T: O(log n), S: O(1)
int findMin(const vector<int>& nums) {
    int n = nums.size();
    int lo = 0;
    int hi = n - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] > nums[hi]) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }

    return nums[lo];
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (findMin(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("rotated", {5, 6, 1, 2, 3, 4}, 1);
    test("not-rotated", {1, 2, 3}, 1);
    test("two-elements", {2, 1}, 1);
    test("single", {7}, 7);
}
