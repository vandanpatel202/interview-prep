# 13. Word Ladder

- **LeetCode:** [#127](https://leetcode.com/problems/word-ladder/)
- **Difficulty:** Hard
- **Pattern:** Graphs (BFS)
- **Target:** Time O(N * L^2), Space O(N * L) where N = |wordList|, L = word length

## Problem

A **transformation sequence** from word `beginWord` to word `endWord` using a dictionary `wordList` is a sequence of words `beginWord -> s_1 -> s_2 -> ... -> s_k` such that:

- Every adjacent pair of words differs by a single letter.
- Every `s_i` for `1 <= i <= k` is in `wordList`. Note that `beginWord` does not need to be in `wordList`.
- `s_k == endWord`.

Given two words, `beginWord` and `endWord`, and a dictionary `wordList`, return the **number of words** in the shortest transformation sequence from `beginWord` to `endWord`, or `0` if no such sequence exists.

## Constraints

- `1 <= beginWord.length <= 10`
- `endWord.length == beginWord.length`
- `1 <= wordList.length <= 5000`
- `wordList[i].length == beginWord.length`
- `beginWord`, `endWord`, and `wordList[i]` consist of lowercase English letters.
- `beginWord != endWord`.
- All the words in `wordList` are **unique**.

## Examples

### Example 1
```
Input:  beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: 5
Explanation: "hit" -> "hot" -> "dot" -> "dog" -> "cog" (5 words)
```

### Example 2
```
Input:  beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]
Output: 0   (endWord not in wordList)
```

### Example 3
```
Input:  beginWord = "a", endWord = "c", wordList = ["a","b","c"]
Output: 2
```

## Hints

<details><summary>Hint 1 — BFS for shortest path</summary>
Treat each word as a node; connect two words with an edge if they differ by exactly one letter. BFS from `beginWord` gives the shortest path in unweighted graphs.
</details>

<details><summary>Hint 2 — neighbor generation</summary>
Don't compare every pair (that's O(N^2 * L)). Instead, for each word, generate "wildcard patterns" like `h*t`, `*it`, `hi*` and bucket words by pattern. Words sharing a pattern are one letter apart.
</details>
