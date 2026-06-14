# 01. Valid Palindrome

- **LeetCode:** [#125](https://leetcode.com/problems/valid-palindrome/)
- **Difficulty:** Easy
- **Pattern:** Two Pointers (opposite ends)
- **Target:** Time O(n), Space O(1)

## Problem

Given a string `s`, return `true` if it is a palindrome after converting all uppercase letters to lowercase and removing all non-alphanumeric characters; otherwise return `false`.

A palindrome reads the same forwards and backwards.

## Constraints

- `1 <= s.length <= 2 * 10^5`
- `s` consists only of printable ASCII characters.

## Examples

### Example 1
```
Input:  s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
```

### Example 2
```
Input:  s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
```

### Example 3
```
Input:  s = " "
Output: true
Explanation: After removing non-alphanumeric chars, s is an empty string. An empty string reads the same both ways.
```

## Hints

<details><summary>Hint 1 — two pointers</summary>
Put one pointer at the start and one at the end. Compare them, then move inward.
</details>

<details><summary>Hint 2 — skipping junk</summary>
Before comparing, advance either pointer past any non-alphanumeric character. Python's `str.isalnum()` and `str.lower()` are your friends.
</details>
