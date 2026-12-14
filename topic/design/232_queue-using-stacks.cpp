// LC 232 Implement Queue using Stacks (Easy) — two stacks, lazy transfer
// FIFO queue with push, pop, peek, empty, built from two stacks only
//
// clarify:
// pop / peek on empty -> not expected (LC), undefined here
// stack ops only -> each vector is used at its back
// empty -> true only if both stacks are empty

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: push onto in, pop from out; refill out from in only when out is empty
// T: O(1) amortized per op, S: O(n)
class MyQueue {
    vector<int> in;    // stack of new pushes, newest on top
    vector<int> out;   // stack in pop order, oldest on top; refilled only when empty

    // moving only when out is empty keeps the order and pays O(1) per element
    void shift() {
        if (!out.empty()) { return; }
        while (!in.empty()) {
            out.push_back(in.back());
            in.pop_back();
        }
    }

public:
    // T: O(1)
    void push(int x) {
        in.push_back(x);
    }

    // T: O(1) amortized
    int pop() {
        shift();
        int x = out.back();
        out.pop_back();
        return x;
    }

    // T: O(1) amortized
    int peek() {
        shift();
        return out.back();
    }

    // T: O(1)
    bool empty() {
        return in.empty() && out.empty();
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    MyQueue q;
    check(q.empty(), "empty");

    q.push(1);
    q.push(2);
    check(q.peek() == 1 && q.pop() == 1, "fifo");

    q.push(3);
    check(q.pop() == 2 && q.pop() == 3, "interleave");
    check(q.empty(), "drained");
}
