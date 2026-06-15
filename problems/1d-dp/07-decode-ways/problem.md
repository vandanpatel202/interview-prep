# 07. Decode Ways

- **LeetCode:** [#91](https://leetcode.com/problems/decode-ways/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n), Space O(1)

## Problem

A message containing letters from `A-Z` can be **encoded** into numbers using the mapping `'A' -> "1"`, `'B' -> "2"`, ..., `'Z' -> "26"`. To **decode** an encoded message, group the digits into valid mappings — for example, `"11106"` can be decoded as `"AAJF"` (`1 1 10 6`) or `"KJF"` (`11 10 6`), but not `"1 11 06"` because `"06"` is not valid.

Given a string `s` containing only digits, return the number of ways to decode it. If decoding is impossible, return `0`. The answer fits in a 32-bit integer.

## Constraints

- `1 <= s.length <= 100`
- `s` contains only digits and may contain leading zero(s).

## Examples

### Example 1
```
Input:  s = "12"
Output: 2
Explanation: "AB" (1 2) or "L" (12).
```

### Example 2
```
Input:  s = "226"
Output: 3
Explanation: "BZ" (2 26), "VF" (22 6), or "BBF" (2 2 6).
```

### Example 3
```
Input:  s = "06"
Output: 0
Explanation: "06" cannot map to "F" because of the leading zero.
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
At position `i`, decode count = (ways from `i+1` if `s[i] != '0'`) + (ways from `i+2` if `s[i:i+2]` is in `10..26`).
</details>

<details><summary>Hint 2 — zeros are tricky</summary>
A `'0'` can only appear as the second digit of `10` or `20` — anywhere else and there are zero decodings.
</details>
