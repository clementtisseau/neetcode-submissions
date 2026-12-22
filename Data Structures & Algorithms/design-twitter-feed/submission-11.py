from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)         # {user1: [user2, user3, ...]}
        self.tweets = defaultdict(set)          # {user1: [tweet10, tweet20, ...]}

        self.time = 1

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].add((self.time, tweetId))

        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        ans = []

        feed = []
        for v in self.follows[userId]:
            for time, tweet in self.tweets[v]:
                feed.append((time, tweet))
        for time, tweet in self.tweets[userId]:
            feed.append((time, tweet))
        
        heapq.heapify_max(feed)
        for _ in range(10):
            if len(feed)>0:
                time, tweet = heapq.heappop_max(feed)
                ans.append(tweet)
        
        return ans
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
