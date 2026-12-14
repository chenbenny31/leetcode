// LC 380 Insert Delete GetRandom O(1) (Medium) — vector + hash map
// a set with insert / remove (return whether it changed) and a uniform getRandom,
// all in average O(1)
//
// clarify:
// insert a present val -> false
// remove a missing val -> false
// getRandom on an empty set -> assumed never called
// uniform -> rand() % size, the slight modulo bias is ignored

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <cstdlib>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;
using std::rand;

// core idea: vector for the random pick, val -> idx map; remove swaps with the back
// T: O(1) average per op, S: O(n)
class RandomizedSet {
    vector<int> vals;                // the elements, in arbitrary order
    unordered_map<int, int> index;   // val -> its position in vals

public:
    // Append and record the position. T: O(1) average.
    bool insert(int val) {
        if (index.count(val)) { return false; }
        index[val] = vals.size();
        vals.push_back(val);
        return true;
    }

    // Move the last element into val's slot, then pop the back. T: O(1) average.
    bool remove(int val) {
        auto it = index.find(val);
        if (it == index.end()) { return false; }
        int last = vals.back();
        vals[it->second] = last;
        index[last] = it->second;   // before erase: val may be last itself
        vals.pop_back();
        index.erase(val);
        return true;
    }

    // Random position in the dense vector. T: O(1).
    int getRandom() { return vals[rand() % vals.size()]; }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    RandomizedSet s;
    check(s.insert(1) && !s.remove(2) && s.insert(2), "lc ex1 ops");
    int r = s.getRandom();
    check(r == 1 || r == 2, "random member");
    check(s.remove(1) && !s.insert(2), "remove, dup insert");
    check(s.getRandom() == 2, "single left");
    check(s.remove(2) && s.insert(2), "remove last");
}
