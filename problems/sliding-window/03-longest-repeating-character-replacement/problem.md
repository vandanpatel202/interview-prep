# 03. Longest Repeating Character Replacement

- **LeetCode:** [#424](https://leetcode.com/problems/longest-repeating-character-replacement/)
- **Difficulty:** Medium
- **Pattern:** Sliding Window
- **Target:** Time O(n), Space O(26)

## Problem

You are given a string `s` and an integer `k`. You can choose any character of the string and change it to any other uppercase English letter. You can perform this operation **at most `k` times**. Return the length of the longest substring containing the same letter you can get after performing the above operations.

## Constraints

- `1 <= s.length <= 10^5`
- `s` consists of only uppercase English letters.
- `0 <= k <= s.length`

## Examples

### Example 1
```
Input:  s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
```

### Example 2
```
Input:  s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA". The substring "BBBB" has the longest repeating letters, which is 4.
```

### Example 3
```
Input:  s = "ABCDE", k = 1
Output: 2
```

## Hints

<details><summary>Hint 1 — approach</summary>
Slide a window and track the count of each character inside it. A window of length `L` is valid iff `L - max_count <= k` — every non-majority char can be replaced.
</details>

<details><summary>Hint 2 — implementation trick</summary>
You do not need to recompute `max_count` precisely when shrinking — letting it stay stale only ever lets the window grow when a longer answer truly exists, so it still produces the right max.
</details>
