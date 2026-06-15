# 09. Edit Distance

- **LeetCode:** [#72](https://leetcode.com/problems/edit-distance/)
- **Difficulty:** Hard
- **Pattern:** 2-D DP
- **Target:** Time O(m*n), Space O(m*n) (or O(n))

## Problem

Given two strings `word1` and `word2`, return the minimum number of operations required to convert `word1` to `word2`.

You have the following three operations permitted on a word:

- Insert a character
- Delete a character
- Replace a character

## Constraints

- `0 <= word1.length, word2.length <= 500`
- `word1` and `word2` consist of lowercase English letters.

## Examples

### Example 1
```
Input:  word1 = "horse", word2 = "ros"
Output: 3
Explanation:
horse -> rorse (replace 'h' with 'r')
rorse -> rose (remove 'r')
rose -> ros (remove 'e')
```

### Example 2
```
Input:  word1 = "intention", word2 = "execution"
Output: 5
```

### Example 3
```
Input:  word1 = "", word2 = "abc"
Output: 3
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
dp[i][j] = min ops to convert word1[:i] to word2[:j]. If chars match, dp[i][j] = dp[i-1][j-1]; else 1 + min(dp[i-1][j-1] (replace), dp[i-1][j] (delete), dp[i][j-1] (insert)).
</details>

<details><summary>Hint 2 — base case</summary>
dp[i][0] = i (delete all of word1[:i]); dp[0][j] = j (insert all of word2[:j]).
</details>
