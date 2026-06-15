# 06. Palindromic Substrings

- **LeetCode:** [#647](https://leetcode.com/problems/palindromic-substrings/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n^2), Space O(1)

## Problem

Given a string `s`, return the number of palindromic substrings in it. A substring is a contiguous sequence of characters. Two substrings are counted separately if they start or end at different indices, even if they have the same content.

## Constraints

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

## Examples

### Example 1
```
Input:  s = "abc"
Output: 3
Explanation: "a", "b", "c".
```

### Example 2
```
Input:  s = "aaa"
Output: 6
Explanation: "a", "a", "a", "aa", "aa", "aaa".
```

### Example 3
```
Input:  s = "aaaa"
Output: 10
```

## Hints

<details><summary>Hint 1 — expand around centers</summary>
For each of the `2n-1` centers, expand outward and count one palindrome per successful expansion.
</details>

<details><summary>Hint 2 — both center types</summary>
Don't forget even-length palindromes — they have a center between two characters.
</details>
