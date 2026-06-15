from solution import Twitter


# --- sample cases from leetcode ---

def test_sample_1_follow_unfollow_flow():
    tw = Twitter()
    tw.postTweet(1, 5)
    assert tw.getNewsFeed(1) == [5]
    tw.follow(1, 2)
    tw.postTweet(2, 6)
    assert tw.getNewsFeed(1) == [6, 5]
    tw.unfollow(1, 2)
    assert tw.getNewsFeed(1) == [5]


def test_sample_2_own_tweets_only():
    tw = Twitter()
    tw.postTweet(1, 10)
    tw.postTweet(1, 20)
    assert tw.getNewsFeed(1) == [20, 10]


def test_sample_3_empty_feed():
    tw = Twitter()
    assert tw.getNewsFeed(1) == []


# --- edge cases ---

def test_at_most_ten_tweets_returned():
    tw = Twitter()
    for i in range(15):
        tw.postTweet(1, i)
    feed = tw.getNewsFeed(1)
    assert feed == list(range(14, 4, -1))
    assert len(feed) == 10


def test_news_feed_merges_self_and_followees_in_order():
    tw = Twitter()
    tw.postTweet(1, 100)   # t=0
    tw.postTweet(2, 200)   # t=1
    tw.postTweet(1, 101)   # t=2
    tw.postTweet(2, 201)   # t=3
    tw.follow(1, 2)
    assert tw.getNewsFeed(1) == [201, 101, 200, 100]


def test_unfollow_then_refollow():
    tw = Twitter()
    tw.postTweet(2, 50)
    tw.follow(1, 2)
    assert tw.getNewsFeed(1) == [50]
    tw.unfollow(1, 2)
    assert tw.getNewsFeed(1) == []
    tw.follow(1, 2)
    assert tw.getNewsFeed(1) == [50]


def test_user_cannot_unfollow_self_silently():
    # Unfollowing yourself should not drop your own tweets from the feed.
    tw = Twitter()
    tw.postTweet(1, 7)
    tw.unfollow(1, 1)
    assert tw.getNewsFeed(1) == [7]
