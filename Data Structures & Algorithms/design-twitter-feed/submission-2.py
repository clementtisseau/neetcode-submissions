import heapq
class Twitter:

    def __init__(self):
        self.time = 0
        self.user_follows = {}      # {user1:{user2, user3, ...}}

        self.tweets = {}            # {user1:[(t1, tweet10), (t3, tweet30)]}


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets.setdefault(userId, []).append((self.time, tweetId))
        # actually there is no need to keep more than 10 posts per userId.
        

    def getNewsFeed(self, userId: int) -> List[int]:        
        feed = []
        # for every person the user is following, we add all their post to the feed
        # Problem : we build a very very big list and it is unnecessary
        for u in self.user_follows.get(userId, set()):
            for tweet in self.tweets.get(u, []):
                feed.append(tweet)
        for tweet in self.tweets.get(userId, []):
            feed.append(tweet)
        
        heapq.heapify_max(feed) # highest time first <=> more recent first

        newsfeed = []
        for _ in range(10):
            if len(feed)>0:
                time, id = heapq.heappop_max(feed)
                newsfeed.append(id)

        return newsfeed
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_follows.setdefault(followerId, set()).add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.user_follows.setdefault(followerId, set()).discard(followeeId)
        
