// LC 398 Random Pick Index (Medium) — hash map value -> list of idx
// pick(target): return a random idx i with nums[i] == target, each equally likely
//
// clarify:
// target present? -> yes, guaranteed
// dups -> that is the point: uniform over all matching idx
// extra memory allowed? -> yes, O(n); if not, reservoir sampling per pick
// random source -> rand() here; mt19937 in production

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

// core idea: group idx by value once; a pick is one random element of the group
// T: O(n) build, O(1) per pick, S: O(n)
class RandomPicker {
    // value -> every idx that holds it
    unordered_map<int, vector<int>> positions;

public:
    RandomPicker(const vector<int>& nums) {
        int n = nums.size();
        for (int i = 0; i < n; i++) {
            positions[nums[i]].push_back(i);
        }
    }

    int pick(int target) {
        const vector<int>& matches = positions[target];
        return matches[rand() % matches.size()];
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    RandomPicker picker({1, 2, 3, 3, 3});
    check(picker.pick(1) == 0, "single-match");
    // cnt[i] = times idx i was picked
    vector<int> cnt(5, 0);
    for (int i = 0; i < 300; i++) {
        cnt[picker.pick(3)]++;
    }
    check(cnt[0] == 0 && cnt[1] == 0, "only-matching-idx");
    check(cnt[2] > 0 && cnt[3] > 0 && cnt[4] > 0, "every-match-picked");
    return 0;
}

// follow-up:
// 1. O(1) extra space -> reservoir: k-th match replaces the pick with prob 1 / k
