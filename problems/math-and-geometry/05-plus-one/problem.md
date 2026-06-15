# 05. Plus One

- **LeetCode:** [#66](https://leetcode.com/problems/plus-one/)
- **Difficulty:** Easy
- **Pattern:** Math & Geometry
- **Target:** Time O(n), Space O(1) extra (output excluded)

## Problem

You are given a **large integer** represented as an integer array `digits`, where each `digits[i]` is the `i`-th digit of the integer. The digits are ordered from **most significant to least significant** in left-to-right order. The large integer does not contain any leading `0`'s.

Increment the large integer by one and return *the resulting array of digits*.

## Constraints

- `1 <= digits.length <= 100`
- `0 <= digits[i] <= 9`
- `digits` does not contain any leading `0`'s.

## Examples

### Example 1
```
Input:  digits = [1,2,3]
Output: [1,2,4]
```

### Example 2
```
Input:  digits = [4,3,2,1]
Output: [4,3,2,2]
```

### Example 3
```
Input:  digits = [9]
Output: [1,0]
```

## Hints

<details><summary>Hint 1 — walk from the right</summary>
Start at the last digit. If it's < 9, increment and return. Otherwise set it to 0 and carry the increment left.
</details>

<details><summary>Hint 2 — full overflow</summary>
If you carry past the most-significant digit (all 9s), prepend a leading 1.
</details>
