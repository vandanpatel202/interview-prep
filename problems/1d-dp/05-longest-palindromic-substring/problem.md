# 05. Longest Palindromic Substring

- **LeetCode:** [#5](https://leetcode.com/problems/longest-palindromic-substring/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n^2), Space O(1)

## Problem

Given a string `s`, return the longest palindromic substring in `s`. If multiple palindromic substrings tie for the longest length, any one of them is an acceptable answer.

## Constraints

- `1 <= s.length <= 1000`
- `s` consists of only digits and English letters.

## Examples

### Example 1
```
Input:  s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
```

### Example 2
```
Input:  s = "cbbd"
Output: "bb"
```

### Example 3
```
Input:  s = "a"
Output: "a"
```

## Hints

<details><summary>Hint 1 — expand around centers</summary>
Every palindrome has a center. There are `2n-1` possible centers (each character, and each gap between characters). Expand outward from each center while characters match.
</details>

<details><summary>Hint 2 — track best</summary>
Keep the start index and length of the longest palindrome found so far; update whenever you find a longer one.
</details>
