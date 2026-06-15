# 04. Permutation in String

- **LeetCode:** [#567](https://leetcode.com/problems/permutation-in-string/)
- **Difficulty:** Medium
- **Pattern:** Sliding Window
- **Target:** Time O(n), Space O(26)

## Problem

Given two strings `s1` and `s2`, return `true` if `s2` contains a **permutation** of `s1`, or `false` otherwise. In other words, return `true` if one of `s1`'s permutations is the substring of `s2`.

## Constraints

- `1 <= s1.length, s2.length <= 10^4`
- `s1` and `s2` consist of lowercase English letters.

## Examples

### Example 1
```
Input:  s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```

### Example 2
```
Input:  s1 = "ab", s2 = "eidboaoo"
Output: false
```

### Example 3
```
Input:  s1 = "adc", s2 = "dcda"
Output: true
```

## Hints

<details><summary>Hint 1 — approach</summary>
Slide a window of length `len(s1)` across `s2`. The window holds a permutation of `s1` iff their character-frequency arrays are equal.
</details>

<details><summary>Hint 2 — keep it O(n)</summary>
Maintain a single count array and a `matches` counter (how many of the 26 letters currently have matching counts). Update both incrementally when a char enters and leaves the window so each step is O(1).
</details>
