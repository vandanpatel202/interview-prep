# 07. Palindrome Partitioning

- **LeetCode:** [#131](https://leetcode.com/problems/palindrome-partitioning/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(n * 2^n), Space O(n)

## Problem

Given a string `s`, partition `s` such that every substring of the partition is a **palindrome**. Return all possible palindrome partitionings of `s`.

## Constraints

- `1 <= s.length <= 16`
- `s` contains only lowercase English letters.

## Examples

### Example 1
```
Input:  s = "aab"
Output: [["a","a","b"],["aa","b"]]
```

### Example 2
```
Input:  s = "a"
Output: [["a"]]
```

### Example 3
```
Input:  s = "aaba"
Output: [["a","a","b","a"],["a","aba"],["aa","b","a"]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Backtrack over cut positions. At index `start`, try every `end` from `start+1`. If `s[start:end]` is a palindrome, recurse with `start=end`; once `start == len(s)`, record `path`.
</details>

<details><summary>Hint 2 — inner order matters</summary>
The cuts within a partition are ordered left-to-right, so the inner list order is canonical. Compare outer lists order-insensitively, but do NOT sort inner lists.
</details>
