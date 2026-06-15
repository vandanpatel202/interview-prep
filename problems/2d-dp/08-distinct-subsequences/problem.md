# 08. Distinct Subsequences

- **LeetCode:** [#115](https://leetcode.com/problems/distinct-subsequences/)
- **Difficulty:** Hard
- **Pattern:** 2-D DP
- **Target:** Time O(m*n), Space O(m*n) (or O(n))

## Problem

Given two strings `s` and `t`, return the number of distinct **subsequences** of `s` which equals `t`.

The test cases are generated so that the answer fits on a 32-bit signed integer.

## Constraints

- `1 <= s.length, t.length <= 1000`
- `s` and `t` consist of English letters.

## Examples

### Example 1
```
Input:  s = "rabbbit", t = "rabbit"
Output: 3
Explanation: There are 3 ways you can generate "rabbit" from "rabbbit".
rabbbit -> rabbit (drop 1st b)
rabbbit -> rabbit (drop 2nd b)
rabbbit -> rabbit (drop 3rd b)
```

### Example 2
```
Input:  s = "babgbag", t = "bag"
Output: 5
```

### Example 3
```
Input:  s = "abc", t = ""
Output: 1
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
dp[i][j] = number of ways s[:i] forms t[:j]. If s[i-1] == t[j-1]: dp[i][j] = dp[i-1][j-1] + dp[i-1][j]; else dp[i][j] = dp[i-1][j].
</details>

<details><summary>Hint 2 — base case</summary>
Empty target can always be formed by exactly one (empty) subsequence: dp[i][0] = 1 for all i. dp[0][j] = 0 for j > 0.
</details>
