# 08. Letter Combinations of a Phone Number

- **LeetCode:** [#17](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(4^n * n), Space O(n)

## Problem

Given a string containing digits from `2-9` inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that `1` does not map to any letters.

```
2 -> "abc"   3 -> "def"   4 -> "ghi"   5 -> "jkl"
6 -> "mno"   7 -> "pqrs"  8 -> "tuv"   9 -> "wxyz"
```

## Constraints

- `0 <= digits.length <= 4`
- `digits[i]` is a digit in the range `['2', '9']`.

## Examples

### Example 1
```
Input:  digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

### Example 2
```
Input:  digits = ""
Output: []
```

### Example 3
```
Input:  digits = "2"
Output: ["a","b","c"]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Backtrack over digit positions. At position `i`, try each letter of the mapping for `digits[i]`, append it, recurse to `i+1`, then pop. At `i == len(digits)`, record the assembled string.
</details>

<details><summary>Hint 2 — empty input</summary>
The empty string is **not** a valid combination — return `[]`, not `[""]`. Check that upfront.
</details>
