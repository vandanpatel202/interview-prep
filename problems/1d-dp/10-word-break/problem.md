# 10. Word Break

- **LeetCode:** [#139](https://leetcode.com/problems/word-break/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n^2 * m) where m is max word length, Space O(n)

## Problem

Given a string `s` and a dictionary of strings `wordDict`, return `true` if `s` can be segmented into a space-separated sequence of one or more dictionary words. The same word in the dictionary may be reused multiple times in the segmentation.

## Constraints

- `1 <= s.length <= 300`
- `1 <= wordDict.length <= 1000`
- `1 <= wordDict[i].length <= 20`
- `s` and `wordDict[i]` consist of only lowercase English letters.
- All strings of `wordDict` are unique.

## Examples

### Example 1
```
Input:  s = "leetcode", wordDict = ["leet","code"]
Output: true
```

### Example 2
```
Input:  s = "applepenapple", wordDict = ["apple","pen"]
Output: true
```

### Example 3
```
Input:  s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
Output: false
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
Let `dp[i]` = "can `s[:i]` be segmented?". Then `dp[i]` is true iff there exists `j < i` with `dp[j]` true and `s[j:i]` in the dictionary.
</details>

<details><summary>Hint 2 — speed up lookup</summary>
Convert `wordDict` to a set for O(1) membership; loop only over `j` within `max_word_length` of `i`.
</details>
