// LC 167 Two Sum II - Input Array Is Sorted (Medium) — two pointers from both ends
// numbers is sorted ascending; return the 1-based idx of the 2 nums adding up to target
//
// clarify:
// exactly one answer? -> yes; return {} if none anyway
// same element twice -> not allowed, left < right
// extra space -> O(1), so no hash map
// overflow -> assume a pair sum fits in int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: sum too small -> only a larger left helps; too big -> a smaller right
// T: O(n), S: O(1)
vector<int> twoSum(const vector<int>& numbers, int target) {
    int left = 0;
    int right = (int)numbers.size() - 1;
    while (left < right) {
        int sum = numbers[left] + numbers[right];
        if (sum < target) {
            left++;
        } else if (sum > target) {
            right--;
        } else {
            return {left + 1, right + 1};
        }
    }
    return {};
}

void test(const string& label, const vector<int>& numbers, int target,
          const vector<int>& want) {
    cout << label << (twoSum(numbers, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("ends", {2, 7, 11, 15}, 17, {1, 4});
    test("inner", {1, 3, 4, 9}, 7, {2, 3});
    test("dup-negative", {-3, -3, 5}, -6, {1, 2});
    test("none", {1, 2}, 9, {});
    return 0;
}
