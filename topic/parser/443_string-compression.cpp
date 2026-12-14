// LC 443 String Compression (Medium) — read / write two pointers
// compress each run in place to char + length (length omitted if 1) with O(1) extra
// space; return the new length
//
// clarify:
// empty chars -> return 0
// run of 10 or more -> one char per digit of the length
// same letter in two separate runs -> each run is compressed on its own
// chars past the returned length -> left as they are

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::to_string;
using std::vector;

// core idea: find each run with a read idx; emit char + count at a write idx behind it
// T: O(n), S: O(1)
int compress(vector<char>& chars) {
    int n = chars.size(), w = 0, i = 0;   // w = next write position
    while (i < n) {
        int j = i;
        while (j < n && chars[j] == chars[i]) {
            j++;
        }

        chars[w] = chars[i];
        w++;
        if (j - i > 1) {
            for (char d : to_string(j - i)) {
                chars[w] = d;
                w++;
            }
        }

        i = j;
    }

    return w;
}

void test(const string& label, const string& s, const string& want) {
    vector<char> chars(s.begin(), s.end());
    int len = compress(chars);
    string got(chars.begin(), chars.begin() + len);
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("runs", "aabbccc", "a2b2c3");
    test("no-runs", "abc", "abc");
    test("multi-digit", "bbbbbbbbbbbb", "b12");
    test("single-char", "z", "z");
}
