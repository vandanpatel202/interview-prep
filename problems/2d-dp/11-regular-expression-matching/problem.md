# 11. Regular Expression Matching

- **LeetCode:** [#10](https://leetcode.com/problems/regular-expression-matching/)
- **Difficulty:** Hard
- **Pattern:** 2-D DP
- **Target:** Time O(m*n), Space O(m*n)

## Problem

Given an input string `s` and a pattern `p`, implement regular expression matching with support for `'.'` and `'*'` where:

- `'.'` Matches any single character.
- `'*'` Matches zero or more of the preceding element.

The matching should cover the **entire** input string (not partial).

## Constraints

- `1 <= s.length <= 20`
- `1 <= p.length <= 20`
- `s` contains only lowercase English letters.
- `p` contains only lowercase English letters, `'.'`, and `'*'`.
- It is guaranteed for each appearance of the character `'*'`, there will be a previous valid character to match.

## Examples

### Example 1
```
Input:  s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".
```

### Example 2
```
Input:  s = "aa", p = "a*"
Output: true
Explanation: '*' means zero or more of the preceding element, 'a'. So "aa" matches "a*".
```

### Example 3
```
Input:  s = "ab", p = ".*"
Output: true
Explanation: ".*" means "zero or more (*) of any character (.)".
```

## Hints

<details><summary>Hint 1 — state</summary>
dp[i][j] = does s[:i] match p[:j]? Build the table bottom-up.
</details>

<details><summary>Hint 2 — star transition</summary>
If p[j-1] == '*': dp[i][j] = dp[i][j-2] (zero occurrences) OR (dp[i-1][j] AND (p[j-2] == s[i-1] OR p[j-2] == '.')) (one+ occurrences). Otherwise match single char.
</details>
