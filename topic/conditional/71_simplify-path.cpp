// LC 71 Simplify Path (Medium) — stack of names
// return the canonical form of an absolute Unix path: single '/' separators, no
// trailing '/', "." skipped, ".." goes up one level
//
// clarify:
// "..." or ".a" -> ordinary names
// ".." at the root -> ignored
// repeated or trailing '/' -> collapsed
// nothing left -> "/"

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: split on '/'; ".." pops the stack, "." is skipped, other names are pushed
// T: O(n), S: O(n)
string simplifyPath(const string& path) {
    vector<string> stk;   // directory names of the canonical path so far
    int n = path.size();
    int i = 0;

    while (i < n) {
        if (path[i] == '/') {
            i++;
            continue;
        }

        int j = i;
        while (j < n && path[j] != '/') {
            j++;
        }

        string name = path.substr(i, j - i);
        i = j;

        if (name == "..") {
            if (!stk.empty()) { stk.pop_back(); }
        } else if (name != ".") {
            stk.push_back(name);
        }
    }

    string result;
    for (const auto& name : stk) {
        result += "/" + name;
    }

    return result.empty() ? "/" : result;
}

void test(const string& label, const string& path, const string& want) {
    cout << label << (simplifyPath(path) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("dots-and-up", "/a/./b/../../c/", "/c");
    test("above-root", "/../", "/");
    test("double-slash", "//a///b", "/a/b");
    test("three-dots-is-a-name", "/a/...", "/a/...");
}
