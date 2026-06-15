# 02. Number of 1 Bits

- **LeetCode:** [#191](https://leetcode.com/problems/number-of-1-bits/)
- **Difficulty:** Easy
- **Pattern:** Bit Manipulation
- **Target:** Time O(k) where k is number of set bits, Space O(1)

## Problem

Write a function that takes the binary representation of a positive integer and returns the number of set bits (also known as the Hamming weight).

## Constraints

- `1 <= n <= 2^31 - 1`

## Examples

### Example 1
```
Input:  n = 11   (binary: 1011)
Output: 3
```

### Example 2
```
Input:  n = 128  (binary: 10000000)
Output: 1
```

### Example 3
```
Input:  n = 2147483645  (binary: 1111111111111111111111111111101)
Output: 30
```

## Hints

<details><summary>Hint 1 — naive</summary>
Check each bit by repeatedly masking with 1 and right-shifting.
</details>

<details><summary>Hint 2 — trick</summary>
`n & (n - 1)` clears the lowest set bit. Loop until `n == 0` to count set bits directly.
</details>
