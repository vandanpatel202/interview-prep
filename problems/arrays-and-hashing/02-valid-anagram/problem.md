# 02. Valid Anagram

- **LeetCode:** [#242](https://leetcode.com/problems/valid-anagram/)
- **Difficulty:** Easy
- **Pattern:** Arrays & Hashing
- **Target:** Time O(n), Space O(1) (26-letter alphabet)

## Problem

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, otherwise `false`. An anagram uses exactly the same characters with the same multiplicity.

## Constraints

- `1 <= s.length, t.length <= 5 * 10^4`
- `s` and `t` consist of lowercase English letters.

## Examples

### Example 1
```
Input:  s = "anagram", t = "nagaram"
Output: true
```

### Example 2
```
Input:  s = "rat", t = "car"
Output: false
```

## Follow-up

What if the inputs contain Unicode? How would the solution adapt?

## Hints

<details><summary>Hint 1 — approach</summary>
If they're anagrams, both strings have identical character counts.
</details>

<details><summary>Hint 2 — early exit</summary>
Different lengths can't be anagrams — return False immediately.
</details>
