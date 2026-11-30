// 16 · Can I Win (game search, Medium) — LC 464, minimax with a bitmask memo
// over the NeetCode cap (2^20-state bitmask memo): read only if time is left
// two players take turns picking a num from 1..maxChoosable, no reuse, adding it to a
// running total; whoever makes the total reach desiredTotal or more wins. Return true
// if the first player can force a win
//
// clarify:
// desiredTotal <= 0 -> the first player wins at once (LC: true)
// 1 + ... + maxChoosable < desiredTotal -> nobody reaches it, so false
// maxChoosable <= 20 -> the used nums fit in an int bitmask

#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;

// can the player to move win; left = what is still needed to reach the total
// memo[used] = 0 unknown, 1 win, 2 lose (left follows from used, so used is the key)
bool canWinFrom(int used, int left, int maxChoose, vector<char>& memo) {
    if (memo[used] != 0) { return memo[used] == 1; }
    for (int x = 1; x <= maxChoose; x++) {
        int bit = 1 << (x - 1);
        if (used & bit) { continue; }
        // taking x wins now, or leaves the other player in a losing position
        if (x >= left || !canWinFrom(used | bit, left - x, maxChoose, memo)) {
            memo[used] = 1;
            return true;
        }
    }
    memo[used] = 2;
    return false;
}

// core idea: a position wins if some move leads to a position that loses for the other
// player; memo by the set of used nums
// T: O(2^m * m), S: O(2^m) — m = maxChoosable
bool canIWin(int maxChoosable, int desiredTotal) {
    if (desiredTotal <= 0) { return true; }
    if (maxChoosable * (maxChoosable + 1) / 2 < desiredTotal) { return false; }
    vector<char> memo(1 << maxChoosable, 0);
    return canWinFrom(0, desiredTotal, maxChoosable, memo);
}

void test(const string& label, int maxChoosable, int desiredTotal, bool want) {
    bool ok = canIWin(maxChoosable, desiredTotal) == want;
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("zero-total", 10, 0, true);
    test("one-pick-wins", 10, 1, true);
    test("unreachable", 3, 7, false);
    test("take-it-all", 5, 5, true);
    test("two-nums-lose", 2, 3, false);
    test("lc-example", 10, 11, false);
}

// follow-up:
// 1. Nim (LC 292) -> lose iff n % 4 == 0: whatever you take, the other makes it 4
// 2. take from either end (LC 486) -> interval DP on the score gap (recommended/13)
