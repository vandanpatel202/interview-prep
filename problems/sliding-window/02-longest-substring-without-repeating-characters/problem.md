# 02. Longest Substring Without Repeating Characters

- **LeetCode:** [#3](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- **Difficulty:** Medium
- **Pattern:** Sliding Window
- **Target:** Time O(n), Space O(min(n, charset))

## Problem

Given a string `s`, find the length of the **longest substring** without repeating characters.

## Constraints

- `0 <= s.length <= 5 * 10^4`
- `s` consists of English letters, digits, symbols and spaces.

## Examples

### Example 1
```
Input:  s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
```

### Example 2
```
Input:  s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
```

### Example 3
```
Input:  s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3. Note that "pwke" is a subsequence, not a substring.
```

## Hints

<details><summary>Hint 1 — approach</summary>
Maintain a sliding window `[left, right]` containing only unique characters. Expand `right`; when a duplicate enters the window, advance `left` until it is gone.
</details>

<details><summary>Hint 2 — data structure</summary>
A set (or a map from char → last index) lets you detect duplicates in O(1). With the index map you can jump `left` directly past the previous occurrence.
</details>
