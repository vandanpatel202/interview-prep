# 02. Longest Common Subsequence

- **LeetCode:** [#1143](https://leetcode.com/problems/longest-common-subsequence/)
- **Difficulty:** Medium
- **Pattern:** 2-D DP
- **Target:** Time O(m*n), Space O(m*n) (or O(min(m,n)))

## Problem

Given two strings `text1` and `text2`, return the length of their longest **common subsequence**. If there is no common subsequence, return `0`.

A **subsequence** of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

A **common subsequence** of two strings is a subsequence that is common to both strings.

## Constraints

- `1 <= text1.length, text2.length <= 1000`
- `text1` and `text2` consist of only lowercase English characters.

## Examples

### Example 1
```
Input:  text1 = "abcde", text2 = "ace"
Output: 3
Explanation: The longest common subsequence is "ace" and its length is 3.
```

### Example 2
```
Input:  text1 = "abc", text2 = "abc"
Output: 3
```

### Example 3
```
Input:  text1 = "abc", text2 = "def"
Output: 0
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
Let dp[i][j] = LCS length of text1[:i] and text2[:j]. If text1[i-1] == text2[j-1], dp[i][j] = dp[i-1][j-1] + 1; else dp[i][j] = max(dp[i-1][j], dp[i][j-1]).
</details>

<details><summary>Hint 2 — base case</summary>
Empty prefix vs anything has LCS 0, so the first row and column of the dp table are zeros.
</details>
