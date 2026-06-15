# 06. Design Twitter

- **LeetCode:** [#355](https://leetcode.com/problems/design-twitter/)
- **Difficulty:** Medium
- **Pattern:** Heap / Priority Queue
- **Target:** `getNewsFeed` in O(F log F + 10 log F) where F = followees followed; other ops O(1) amortized

## Problem

Design a simplified version of Twitter where users can post tweets, follow/unfollow another user, and see the **10 most recent** tweets in their news feed.

Implement the `Twitter` class:
- `Twitter()` initializes your twitter object.
- `void postTweet(int userId, int tweetId)` composes a new tweet with ID `tweetId` by the user `userId`. Each call will be made with a unique `tweetId`.
- `List<Integer> getNewsFeed(int userId)` retrieves the **10 most recent** tweet IDs in the user's news feed. Each item must be posted by users whom the user followed or by the user themself. Tweets must be ordered from **most recent to least recent**.
- `void follow(int followerId, int followeeId)` the user `followerId` started following the user `followeeId`.
- `void unfollow(int followerId, int followeeId)` the user `followerId` started unfollowing the user `followeeId`.

## Constraints

- `1 <= userId, followerId, followeeId <= 500`
- `0 <= tweetId <= 10^4`
- All tweet IDs are unique.
- At most `3 * 10^4` calls in total.

## Examples

### Example 1
```
Input:
  ["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"]
  [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]
Output:
  [null, null, [5], null, null, [6, 5], null, [5]]
```

### Example 2
```
Input:
  ["Twitter", "postTweet", "postTweet", "getNewsFeed"]
  [[], [1, 10], [1, 20], [1]]
Output:
  [null, null, null, [20, 10]]
```

### Example 3
```
Input:
  ["Twitter", "getNewsFeed"]
  [[], [1]]
Output:
  [null, []]
```

## Hints

<details><summary>Hint 1 — storage</summary>
Per user: a list of `(timestamp, tweetId)` and a set of followees. Use a global monotonically increasing counter for timestamps.
</details>

<details><summary>Hint 2 — feed merge</summary>
`getNewsFeed` is a k-way merge of the user's own + followees' tweet lists, take the 10 with the largest timestamps. A max-heap of `(-timestamp, list_index, next_index)` handles it cleanly.
</details>
