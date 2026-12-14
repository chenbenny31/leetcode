// LC 307 Range Sum Query - Mutable (Medium) — Fenwick tree
// support update(index, val) and sumRange(left, right)
//
// clarify:
// update -> sets the value, does not add to it
// sumRange ends -> both inclusive
// idx out of range -> not checked, assumed valid
// sum overflow -> int is enough at the given limits (n <= 3e4, |val| <= 100)

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: point update and prefix sum touch O(log n) cells; range = 2 prefixes
// T: O(log n) per call, O(n log n) build, S: O(n)
class NumArray {
    int n;
    vector<int> nums;   // cur values
    // tree[i] = sum of the lowbit(i) values ending at 1-based position i
    vector<int> tree;

    // Add delta at idx i, climbing by lowbit. T: O(log n), S: O(1).
    void add(int i, int delta) {
        for (i++; i <= n; i += i & -i) { tree[i] += delta; }
    }

    // Sum of nums[0..i-1], descending by lowbit. T: O(log n), S: O(1).
    int prefix(int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) { sum += tree[i]; }
        return sum;
    }

public:
    // Add the values one by one. T: O(n log n), S: O(n).
    NumArray(const vector<int>& values) : n(values.size()), nums(n, 0), tree(n + 1, 0) {
        for (int i = 0; i < n; i++) { update(i, values[i]); }
    }

    // Add the difference from the old value. T: O(log n), S: O(1).
    void update(int index, int val) {
        add(index, val - nums[index]);
        nums[index] = val;
    }

    // T: O(log n), S: O(1).
    int sumRange(int left, int right) {
        return prefix(right + 1) - prefix(left);
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    NumArray a({4, -1, 3, 2});
    check(a.sumRange(0, 3) == 8 && a.sumRange(1, 2) == 2, "initial");

    a.update(1, 5);
    check(a.sumRange(0, 1) == 9 && a.sumRange(0, 3) == 14, "update");

    a.update(1, 5);
    check(a.sumRange(0, 3) == 14, "same-value-again");
    check(a.sumRange(2, 2) == 3, "single");
}
