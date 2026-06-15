"""
355. Design Twitter
https://leetcode.com/problems/design-twitter/
"""
from typing import List


class Twitter:
    def __init__(self):
        """
        Approach:
        Time:  O(?)
        Space: O(?)
        """
        raise NotImplementedError("implement Twitter.__init__")

    def postTweet(self, userId: int, tweetId: int) -> None:
        raise NotImplementedError("implement Twitter.postTweet")

    def getNewsFeed(self, userId: int) -> List[int]:
        raise NotImplementedError("implement Twitter.getNewsFeed")

    def follow(self, followerId: int, followeeId: int) -> None:
        raise NotImplementedError("implement Twitter.follow")

    def unfollow(self, followerId: int, followeeId: int) -> None:
        raise NotImplementedError("implement Twitter.unfollow")
