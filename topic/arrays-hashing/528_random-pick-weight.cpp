// LC 528 Random Pick with Weight (Medium) — prefix sums + binary search
// pickIndex() returns i with probability w[i] / sum(w)
//
// clarify:
// weights -> assumed positive ints
// empty w -> assumed non-empty
// overflow -> assumed sum(w) fits int
// uniform -> rand() % total, the modulo bias is ignored

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>

using std::cout;
using std::string;
using std::vector;
using std::rand;

// core idea: prefix sums; draw r in [1, total] and binary search its bucket
// T: O(n) build, O(log n) pick, S: O(n)
class WeightedPicker {
    vector<int> prefix;   // prefix[i] = w[0] + ... + w[i]

public:
    // Running prefix sums of the weights. T: O(n), S: O(n).
    WeightedPicker(const vector<int>& w) {
        int sum = 0;
        for (int x : w) {
            sum += x;
            prefix.push_back(sum);
        }
    }

    // binary search the first i with prefix[i] >= r. T: O(log n).
    int indexFor(int r) {
        int n = prefix.size();
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (prefix[mid] < r) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }

        return lo;
    }

    // r in [1, total]: index i owns (prefix[i-1], prefix[i]], w[i] values. T: O(log n).
    int pickIndex() { return indexFor(rand() % prefix.back() + 1); }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    WeightedPicker a({1, 3});
    check(a.indexFor(1) == 0 && a.indexFor(2) == 1 && a.indexFor(4) == 1, "two weights");
    WeightedPicker b({2, 5, 3});
    check(b.indexFor(2) == 0 && b.indexFor(3) == 1 && b.indexFor(7) == 1, "boundaries");
    check(b.indexFor(8) == 2 && b.indexFor(10) == 2, "last bucket");
    int i = b.pickIndex();
    check(i >= 0 && i < 3, "pick in range");
}
