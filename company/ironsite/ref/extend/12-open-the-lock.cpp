// 12 · Open the Lock (puzzle BFS, Medium) — LC 752, BFS over the 10^4 states
// 4 wheels of digits, start "0000"; one move turns one wheel one step up or down
// (9 -> 0 and 0 -> 9 wrap). The lock jams in any state from deadends. Return the min
// num of moves to reach target, or -1
//
// clarify:
// "0000" is a deadend -> -1 at once
// target is "0000" -> 0
// each state -> 8 neighbors (4 wheels, 2 directions)

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <unordered_set>
using std::cout;
using std::string;
using std::vector;
using std::queue;
using std::unordered_set;

// core idea: states are nodes and one turn is an edge; BFS by levels from "0000",
// with the deadends marked seen from the start so they are never entered
// T: O(10^4 * 8), S: O(10^4)
int openLock(const vector<string>& deadends, const string& target) {
    // states not to enter again: the deadends plus every state already queued
    unordered_set<string> seen(deadends.begin(), deadends.end());
    if (seen.count("0000")) { return -1; }
    seen.insert("0000");
    queue<string> q;
    q.push("0000");
    int steps = 0;
    while (!q.empty()) {
        int sz = q.size();
        for (int i = 0; i < sz; i++) {
            string cur = q.front();
            q.pop();
            if (cur == target) { return steps; }
            for (int w = 0; w < 4; w++) {
                // + 9 is one step down, mod 10
                for (int delta : {1, 9}) {
                    string nxt = cur;
                    nxt[w] = '0' + (cur[w] - '0' + delta) % 10;
                    if (seen.count(nxt)) { continue; }
                    seen.insert(nxt);
                    q.push(nxt);
                }
            }
        }
        steps++;
    }
    return -1;
}

void test(const string& label, const vector<string>& deadends, const string& target,
          int want) {
    cout << label << (openLock(deadends, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("already-open", {}, "0000", 0);
    test("one-turn", {}, "0001", 1);
    test("wrap-down", {}, "0009", 1);
    test("two-wheels", {}, "0011", 2);
    test("start-dead", {"0000"}, "0001", -1);
    test("detour", {"0001"}, "0002", 4);
    test("boxed-in", {"0001", "0010", "0100", "1000", "0009", "0090", "0900", "9000"},
         "1111", -1);
}

// follow-up:
// 1. faster -> BFS from both ends, always grow the smaller frontier
// 2. state as an int (0..9999) -> vector<bool> seen instead of a hash set
// 3. the sequence of moves -> parent map, walk back from target
