# 07. Multiply Strings

- **LeetCode:** [#43](https://leetcode.com/problems/multiply-strings/)
- **Difficulty:** Medium
- **Pattern:** Math & Geometry
- **Target:** Time O(m*n), Space O(m+n)

## Problem

Given two non-negative integers `num1` and `num2` represented as strings, return the product of `num1` and `num2`, **also represented as a string**.

**Note:** You must not use any built-in BigInteger library or convert the inputs to integer directly.

## Constraints

- `1 <= num1.length, num2.length <= 200`
- `num1` and `num2` consist of digits only.
- Both `num1` and `num2` do not contain any leading zero, except the number `0` itself.

## Examples

### Example 1
```
Input:  num1 = "2", num2 = "3"
Output: "6"
```

### Example 2
```
Input:  num1 = "123", num2 = "456"
Output: "56088"
```

### Example 3
```
Input:  num1 = "0", num2 = "12345"
Output: "0"
```

## Hints

<details><summary>Hint 1 — grid of partial products</summary>
Use a result array of size `m + n`. Digit `num1[i]` times digit `num2[j]` contributes to positions `i + j` and `i + j + 1` (carry).
</details>

<details><summary>Hint 2 — normalize</summary>
After accumulating all digit-pair products, walk the result array right-to-left propagating carries, then strip any leading zero.
</details>
