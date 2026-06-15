# 05. Minimum Window Substring

- **LeetCode:** [#76](https://leetcode.com/problems/minimum-window-substring/)
- **Difficulty:** Hard
- **Pattern:** Sliding Window
- **Target:** Time O(n + m), Space O(charset)

## Problem

Given two strings `s` and `t` of lengths `m` and `n` respectively, return the **minimum window substring** of `s` such that every character in `t` (**including duplicates**) is included in the window. If there is no such substring, return the empty string `""`. The testcases guarantee that the answer is **unique**.

## Constraints

- `m == s.length`
- `n == t.length`
- `1 <= m, n <= 10^5`
- `s` and `t` consist of uppercase and lowercase English letters.

## Examples

### Example 1
```
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
```

### Example 2
```
Input:  s = "a", t = "a"
Output: "a"
```

### Example 3
```
Input:  s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window. Since the largest window of s only has one 'a', return empty.
```

## Hints

<details><summary>Hint 1 — approach</summary>
Use a "grow then shrink" sliding window: expand `right` until the window covers all of `t`'s required characters, then advance `left` as far as possible while it still covers `t`. Track the best (shortest) valid window seen.
</details>

<details><summary>Hint 2 — tracking coverage</summary>
Keep `need[c]` (required counts from `t`) and `have[c]` (current counts in window). A `formed` counter — how many distinct chars currently meet their requirement — lets you check validity in O(1) on every step.
</details>
