# problem:
# LC 1236 Web Crawler (Medium)
# crawl from startUrl with htmlParser.getUrls, keeping only urls on startUrl's
# hostname; return every url reached

# clarify:
# url format -> assumed "http://host..." for every url
# subdomain or port -> a different host, the whole host str is compared
# cycles and repeated links -> each url returned once
# output order -> any, here BFS discovery order

# design:
# BFS with a seen set
# queue each same-host URL once and use the supplied parser to fetch links


from collections import deque


# T: O(V + E) with bounded URL lengths, S: O(V)
def crawl(start_url, html_parser):
    host = start_url.split("/")[2]
    seen = {start_url}
    queue = deque([start_url])
    while queue:
        cur = queue.popleft()
        for nxt in html_parser.getUrls(cur):
            if nxt.split("/")[2] == host and nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return list(seen)


def test(label, links, want):
    class Parser:
        def getUrls(self, url):
            return links

    got = sorted(crawl("http://a", Parser()))
    print(label, "PASS" if got == want else "FAIL")


def main():
    links = ["http://a", "http://a/x", "http://b"]
    test("same-host", links, ["http://a", "http://a/x"])
    test("isolated", [], ["http://a"])


main()


# follow-up:
# 1. concurrency -> use a bounded pool with one owner of seen
# 2. depth cap -> queue each URL with its distance
