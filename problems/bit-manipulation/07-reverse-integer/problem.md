# 07. Reverse Integer

- **LeetCode:** [#7](https://leetcode.com/problems/reverse-integer/)
- **Difficulty:** Medium
- **Pattern:** Bit Manipulation
- **Target:** Time O(log|x|), Space O(1)

## Problem

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-2^31, 2^31 - 1]`, then return `0`.

Assume the environment does not allow you to store 64-bit integers.

## Constraints

- `-2^31 <= x <= 2^31 - 1`

## Examples

### Example 1
```
Input:  x = 123
Output: 321
```

### Example 2
```
Input:  x = -123
Output: -321
```

### Example 3
```
Input:  x = 120
Output: 21
```

## Hints

<details><summary>Hint 1 — digit pop/push</summary>
Repeatedly extract the last digit with `x % 10` (mind negatives) and append it to the reversed value with `rev = rev * 10 + digit`.
</details>

<details><summary>Hint 2 — overflow check</summary>
Before each multiply-and-add, check whether `rev` would exceed `2^31 - 1` (or fall below `-2^31`). Return `0` if so.
</details>
