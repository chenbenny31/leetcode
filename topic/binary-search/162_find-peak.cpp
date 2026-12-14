// LC 162 Find Peak Element (Medium) — binary search on the slope
// idx of any element greater than its neighbors, in O(log n)
//
// clarify:
// ends -> the outside neighbors count as -infinity
// equal neighbors -> assumed none
// several peaks -> any one of them
// empty input -> assumed n >= 1

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: nums[mid] < nums[mid + 1] -> a peak is right of mid, else at or left
// T: O(log n), S: O(1)
int findPeakElement(const vector<int>& nums) {
    int n = nums.size();
    int lo = 0;
    int hi = n - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] < nums[mid + 1]) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }

    return lo;
}

void test(const string& label, const vector<int>& nums) {
    int n = nums.size();
    int p = findPeakElement(nums);
    bool ok = p >= 0 && p < n;
    if (ok && p > 0 && nums[p - 1] > nums[p]) { ok = false; }
    if (ok && p < n - 1 && nums[p + 1] > nums[p]) { ok = false; }
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-peak", {1, 3, 2});
    test("two-peaks", {1, 3, 1, 4, 2});
    test("increasing", {1, 2, 3});
    test("single", {5});
}
