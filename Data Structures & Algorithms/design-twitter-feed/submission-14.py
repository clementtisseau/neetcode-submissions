from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)         # {user1: [user2, user3, ...]}
        self.tweets = defaultdict(list)          # {user1: [tweet10, tweet20, ...]}

        self.time = 1

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))

        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        

        feed = []
        for u in self.follows[userId] | {userId}:
            if self.tweets[u]:
                time, tweet = self.tweets[u][-1]
                i = len(self.tweets[u])-1

                feed.append((time, tweet, u, i))
            
        
        heapq.heapify_max(feed)

        ans = []
        while feed and len(ans)<10:
            time, tweet, u, i = heapq.heappop_max(feed)
            ans.append(tweet)
            if i>0:
                time, tweet = self.tweets[u][i-1][0], self.tweets[u][i-1][1]
                heapq.heappush_max(feed, (time, tweet, u, i-1))
        
        return ans
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
