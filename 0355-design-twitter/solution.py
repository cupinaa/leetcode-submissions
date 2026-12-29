class Twitter:

    def __init__(self):
        self.fw = {}
        self.tw = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tw:
            self.tw[userId] = []
        self.tw[userId].append([self.time, tweetId])
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> list[int]:
        h = []
        lis = set(self.fw.get(userId, set()))
        lis.add(userId)
        for t in lis:
            for time, tweetId in self.tw.get(t, []):
                heapq.heappush(h, (-time, tweetId))
        res = []
        for i in range(10):
            if not h:
                break
            res.append(heapq.heappop(h)[1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.fw:
            self.fw[followerId] = set()
        self.fw[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.fw:
            self.fw[followerId].discard(followeeId)

        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)
