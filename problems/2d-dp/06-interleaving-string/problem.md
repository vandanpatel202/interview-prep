# 06. Interleaving String

- **LeetCode:** [#97](https://leetcode.com/problems/interleaving-string/)
- **Difficulty:** Medium
- **Pattern:** 2-D DP
- **Target:** Time O(m*n), Space O(m*n) (or O(n))

## Problem

Given strings `s1`, `s2`, and `s3`, find whether `s3` is formed by an **interleaving** of `s1` and `s2`.

An **interleaving** of two strings `s` and `t` is a configuration where `s` and `t` are divided into `n` and `m` substrings respectively, such that:

- `s = s1 + s2 + ... + sn`
- `t = t1 + t2 + ... + tm`
- `|n - m| <= 1`
- The interleaving is `s1 + t1 + s2 + t2 + s3 + t3 + ...` or `t1 + s1 + t2 + s2 + t3 + s3 + ...`

**Note:** `a + b` is the concatenation of strings `a` and `b`.

## Constraints

- `0 <= s1.length, s2.length <= 100`
- `0 <= s3.length <= 200`
- `s1`, `s2`, and `s3` consist of lowercase English letters.

## Examples

### Example 1
```
Input:  s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"
Output: true
```

### Example 2
```
Input:  s1 = "aabcc", s2 = "dbbca", s3 = "aadbbbaccc"
Output: false
```

### Example 3
```
Input:  s1 = "", s2 = "", s3 = ""
Output: true
```

## Hints

<details><summary>Hint 1 — state</summary>
dp[i][j] = can s3[:i+j] be formed by interleaving s1[:i] and s2[:j]?
</details>

<details><summary>Hint 2 — transition</summary>
dp[i][j] is true if (dp[i-1][j] and s1[i-1] == s3[i+j-1]) or (dp[i][j-1] and s2[j-1] == s3[i+j-1]). If lengths don't match (m+n != len(s3)), return false immediately.
</details>
