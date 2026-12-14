// LC 1242 Web Crawler Multithreaded (Medium, premium) — threaded BFS
// crawl every url with startUrl's hostname via htmlParser.getUrls, fetching
// concurrently; return all reached urls
//
// clarify:
// url form -> "http://host[/path]", assumed (given)
// links to other hosts -> skipped, never fetched
// cycles or repeated links -> each url is fetched once (seen set)
// output order -> any

#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <unordered_set>
#include <algorithm>
#include <thread>
#include <mutex>
#include <functional>

using std::cout;
using std::string;
using std::vector;
using std::map;
using std::unordered_set;
using std::sort;
using std::thread;
using std::mutex;
using std::lock_guard;
using std::ref;
using std::cref;

// Stand-in for the judge's HtmlParser interface.
struct HtmlParser {
    map<string, vector<string>> links;   // url -> urls on that page
    vector<string> getUrls(string url) {
        auto it = links.find(url);
        return it == links.end() ? vector<string>() : it->second;
    }
};

// core idea: the text after "http://" up to the next '/'
// T: O(|url|), S: O(|url|)
string hostOf(const string& url) {
    int n = url.size();
    int begin = 7;   // just past "http://"
    int end = begin;
    while (end < n && url[end] != '/') { end++; }
    return url.substr(begin, end - begin);
}

// core idea: fetch one url; add its new same-host links to seen and nxt
// T: O(links on the page), S: O(new links)
void crawlPage(HtmlParser& htmlParser, const string& url, const string& host,
               unordered_set<string>& seen, vector<string>& nxt, mutex& mu) {
    for (const string& link : htmlParser.getUrls(url)) {
        if (hostOf(link) != host) { continue; }
        lock_guard<mutex> lock(mu);
        if (seen.insert(link).second) { nxt.push_back(link); }
    }
}

// core idea: BFS by level: one thread per url, all joined before the next level
// T: O(V+E) work, S: O(V + L) for L urls in the widest level
vector<string> crawl(string startUrl, HtmlParser htmlParser) {
    string host = hostOf(startUrl);
    unordered_set<string> seen = {startUrl};   // every url reached so far
    vector<string> cur = {startUrl};           // urls of the cur level
    mutex mu;                                  // guards seen and nxt
    while (!cur.empty()) {
        vector<string> nxt;                    // new urls for the next level
        // production: a fixed thread pool with a shared work queue
        vector<thread> workers;
        for (const string& url : cur) {
            workers.emplace_back(crawlPage, ref(htmlParser), cref(url), cref(host),
                                 ref(seen), ref(nxt), ref(mu));
        }

        for (thread& t : workers) { t.join(); }
        cur = nxt;
    }

    return vector<string>(seen.begin(), seen.end());
}

void test(const string& label, const string& startUrl, const HtmlParser& parser,
          vector<string> want) {
    vector<string> got = crawl(startUrl, parser);
    sort(got.begin(), got.end());
    sort(want.begin(), want.end());
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    HtmlParser parser;
    parser.links = {
        {"http://a.com", {"http://a.com/x", "http://b.com", "http://a.com/y"}},
        {"http://a.com/x", {"http://a.com", "http://a.com/z"}},
        {"http://a.com/y", {"http://a.com/z"}},
        {"http://b.com", {"http://a.com/hidden"}}};
    test("same-host-and-cycle", "http://a.com", parser,
         {"http://a.com", "http://a.com/x", "http://a.com/y", "http://a.com/z"});
    test("no-links", "http://a.com/z", parser, {"http://a.com/z"});
    test("other-host-start", "http://b.com", parser, {"http://b.com"});
}
