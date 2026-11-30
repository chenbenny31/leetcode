// 10 · Find the Winner of the Circular Game (turn-based game, Medium) — LC 1823
// friends 1..n sit in a circle. Start at friend 1, count k friends clockwise (the one
// you start on counts as 1); the k-th leaves, and counting goes on from the next
// friend. Return the last friend left
//
// clarify:
// k = 1 -> the friend you start on leaves each time, so n is last
// k > n -> counting wraps around the circle

#include <iostream>
#include <string>
#include <queue>
using std::cout;
using std::string;
using std::queue;

// solution 1: simulate with a queue; move k - 1 friends to the back, remove the next
// T: O(n * k), S: O(n)
int findTheWinner(int n, int k) {
    // circle in clockwise order, the friend to count from at the front
    queue<int> circle;
    for (int i = 1; i <= n; i++) { circle.push(i); }
    while (circle.size() > 1) {
        for (int i = 0; i < k - 1; i++) {
            circle.push(circle.front());
            circle.pop();
        }
        circle.pop();
    }
    return circle.front();
}

// solution 2: Josephus recurrence, 0-based: f(1) = 0, f(i) = (f(i - 1) + k) % i
// T: O(n), S: O(1)
int findTheWinnerMath(int n, int k) {
    int pos = 0;
    for (int i = 2; i <= n; i++) { pos = (pos + k) % i; }
    return pos + 1;
}

void test(const string& label, int n, int k, int want) {
    bool ok = findTheWinner(n, k) == want && findTheWinnerMath(n, k) == want;
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-friend", 1, 1, 1);
    test("k-1", 3, 1, 3);
    test("k-wraps", 2, 3, 2);
    test("lc-example-1", 5, 2, 3);
    test("lc-example-2", 6, 5, 1);
}

// follow-up:
// 1. the order friends leave -> record circle.front() before each pop
// 2. why the recurrence -> after the first one leaves, the rest is the same game with
//    i - 1 friends, shifted by k
