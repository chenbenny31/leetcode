# problem:
# LC 355 Design Twitter (Medium)
# postTweet, follow, unfollow; getNewsFeed returns the 10 newest tweet ids from the
# user and their followees, newest first

# clarify:
# own tweets -> always in the feed
# follow yourself or follow twice -> no dup tweets
# unfollow someone not followed -> no effect
# unknown user -> empty feed

# design:
# k-way merge with a heap
# k-way merge of followees' tweets, max-heap by time


import heapq


# T: O(1) update, O(F + 10 log(F+1)) feed for F followees, S: O(tweets + follows)
class Twitter:
    def __init__(self):
        # tweets[user] = (time, tweet_id), oldest first
        self.tweets = {}
        # follows[user] = users that user follows
        self.follows = {}
        self.time = 0

    def postTweet(self, user_id, tweet_id):
        if user_id not in self.tweets:
            self.tweets[user_id] = []
        self.tweets[user_id].append((self.time, tweet_id))
        self.time += 1

    # the 10 latest tweets of the user and the followees. O(F + 10 log F)
    def getNewsFeed(self, user_id):
        users = [user_id]
        for followee in self.follows.get(user_id, set()):
            users.append(followee)
        # (-time, user, pos): the newest tweet on top
        heap = []
        for user in users:
            if user in self.tweets:
                pos = len(self.tweets[user]) - 1
                heapq.heappush(heap, (-self.tweets[user][pos][0], user, pos))
        feed = []
        while heap and len(feed) < 10:
            _, user, pos = heapq.heappop(heap)
            feed.append(self.tweets[user][pos][1])
            if pos > 0:
                heapq.heappush(heap, (-self.tweets[user][pos - 1][0], user, pos - 1))
        return feed

    def follow(self, follower_id, followee_id):
        if follower_id == followee_id:
            return
        if follower_id not in self.follows:
            self.follows[follower_id] = set()
        self.follows[follower_id].add(followee_id)

    def unfollow(self, follower_id, followee_id):
        if follower_id in self.follows:
            self.follows[follower_id].discard(followee_id)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    app = Twitter()
    app.postTweet(1, 10)
    app.follow(1, 2)
    app.postTweet(2, 20)
    test("following", app.getNewsFeed(1), [20, 10])
    app.unfollow(1, 2)
    test("unfollow", app.getNewsFeed(1), [10])
    app.follow(1, 1)
    app.postTweet(1, 30)
    test("own", app.getNewsFeed(1), [30, 10])
    test("empty", app.getNewsFeed(3), [])


main()


# follow-up:
# 1. heavy read traffic -> cache a bounded timeline per active user
# 2. related problem -> heap/must/merge-k-sorted-lists.py
