# 06. Pow(x, n)

- **LeetCode:** [#50](https://leetcode.com/problems/powx-n/)
- **Difficulty:** Medium
- **Pattern:** Math & Geometry
- **Target:** Time O(log n), Space O(log n) recursion or O(1) iterative

## Problem

Implement `pow(x, n)`, which calculates `x` raised to the power `n` (i.e., `x^n`).

## Constraints

- `-100.0 < x < 100.0`
- `-2^31 <= n <= 2^31 - 1`
- `n` is an integer.
- Either `x != 0` or `n > 0`.
- `-10^4 <= x^n <= 10^4`

## Examples

### Example 1
```
Input:  x = 2.00000, n = 10
Output: 1024.00000
```

### Example 2
```
Input:  x = 2.10000, n = 3
Output: 9.26100
```

### Example 3
```
Input:  x = 2.00000, n = -2
Output: 0.25000
Explanation: 2^-2 = 1/2^2 = 1/4 = 0.25
```

## Hints

<details><summary>Hint 1 — halve the exponent</summary>
Use fast exponentiation: x^n = (x^(n/2))^2 when n is even, and x * (x^((n-1)/2))^2 when n is odd.
</details>

<details><summary>Hint 2 — negative n</summary>
For negative exponents, compute the positive case and return its reciprocal. Be careful with `n = INT_MIN`.
</details>
