// LC 68 Text Justification (Hard) — greedy line packing
// pack words greedily into lines of exactly maxWidth, extra spaces going to the left
// gaps first; the last line and single-word lines are left-justified
//
// clarify:
// word longer than maxWidth -> assumed not to happen (the packing loop would not end)
// no words -> return {}
// uneven spaces -> the leftmost gaps get one more each
// last line / single word -> one space between words, pad on the right

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: take as many words as fit, then split the spare spaces over the gaps
// T: O(total output chars), S: O(output)
vector<string> fullJustify(vector<string>& words, int maxWidth) {
    int n = words.size();
    vector<string> lines;
    int i = 0;

    while (i < n) {
        // words[i..j) fit on one line with one space between each; len = letters only
        int j = i, len = 0;
        while (j < n && len + (int)words[j].size() + (j - i) <= maxWidth) {
            len += words[j].size();
            j++;
        }

        int gaps = j - i - 1;
        string line = words[i];
        if (j == n || gaps == 0) {
            for (int k = i + 1; k < j; k++) {
                line += " " + words[k];
            }

            line += string(maxWidth - line.size(), ' ');
        } else {
            int spaces = maxWidth - len;
            for (int k = i + 1; k < j; k++) {
                // the first (spaces % gaps) gaps get one extra space
                int cnt = spaces / gaps + (k - i <= spaces % gaps ? 1 : 0);
                line += string(cnt, ' ') + words[k];
            }
        }

        lines.push_back(line);
        i = j;
    }

    return lines;
}

void test(const string& label, vector<string> words, int maxWidth,
          const vector<string>& want) {
    cout << label << (fullJustify(words, maxWidth) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("extra-left", {"go", "to", "the", "big", "end"}, 10,
         {"go  to the", "big end   "});
    test("single-word-line", {"ab", "cdefgh", "i"}, 6, {"ab    ", "cdefgh", "i     "});
    test("one-word", {"hi"}, 4, {"hi  "});
}
