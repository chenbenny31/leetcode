// 12 · Minimum Replacements to Sort the Array (Moveworks OA 2024, Hard) — LC 2366
// one operation replaces x by two positive ints that sum to x (they stay in x's place);
// return the min num of operations that make the array non-decreasing
//
// clarify:
// values up to 1e9, n up to 1e5 -> the answer can pass 2^31: long long
// already sorted -> 0

#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;

// core idea: the last element never needs splitting; walk right to left with
// prev = the largest value allowed here. Split x into the fewest pieces <= prev:
// parts = ceil(x / prev); split as evenly as possible so the smallest piece,
// x / parts, is as large as possible -> it becomes the new prev
// T: O(n), S: O(1)
long long minimumReplacement(const vector<int>& nums) {
    int n = nums.size();
    long long ops = 0;
    long long prev = nums[n - 1];
    for (int i = n - 2; i >= 0; i--) {
        long long x = nums[i];
        if (x <= prev) {
            prev = x;
            continue;
        }
        long long parts = (x + prev - 1) / prev;
        ops += parts - 1;
        prev = x / parts;
    }
    return ops;
}

void test(const string& label, const vector<int>& nums, long long want) {
    cout << label << (minimumReplacement(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-element", {5}, 0);
    test("sorted", {1, 2, 3}, 0);
    test("equal-ok", {2, 2}, 0);
    test("even-split", {4, 2}, 1);
    test("uneven-split", {10, 3}, 3);
    test("lc-example", {3, 9, 3}, 2);
    test("split-lowers-bound", {3, 5, 3}, 2);
    test("chain", {12, 9, 7, 6, 17, 19, 21}, 6);
}

// follow-up:
// 1. why x / parts -> an even split keeps the smallest piece as large as possible
// 2. why right to left -> the last element is never split, so it fixes the first bound
