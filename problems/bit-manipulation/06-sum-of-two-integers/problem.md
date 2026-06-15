# 06. Sum of Two Integers

- **LeetCode:** [#371](https://leetcode.com/problems/sum-of-two-integers/)
- **Difficulty:** Medium
- **Pattern:** Bit Manipulation
- **Target:** Time O(1) (bounded by 32 iterations), Space O(1)

## Problem

Given two integers `a` and `b`, return the sum of the two integers without using the operators `+` and `-`.

## Constraints

- `-1000 <= a, b <= 1000`

## Examples

### Example 1
```
Input:  a = 1, b = 2
Output: 3
```

### Example 2
```
Input:  a = 2, b = 3
Output: 5
```

### Example 3
```
Input:  a = -1, b = 1
Output: 0
```

## Hints

<details><summary>Hint 1 — half adder</summary>
`a ^ b` is the sum without carries. `(a & b) << 1` is the carry. Loop until the carry is zero.
</details>

<details><summary>Hint 2 — Python overflow</summary>
Python ints are unbounded. Mask with `0xFFFFFFFF` to emulate a 32-bit register and convert back to a signed result when the sign bit is set.
</details>
