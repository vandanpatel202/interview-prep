# 04. Happy Number

- **LeetCode:** [#202](https://leetcode.com/problems/happy-number/)
- **Difficulty:** Easy
- **Pattern:** Math & Geometry
- **Target:** Time O(log n) per step, Space O(1) with cycle detection

## Problem

Write an algorithm to determine if a number `n` is **happy**. A happy number is defined by the following process:

1. Starting with any positive integer, replace the number by the sum of the squares of its digits.
2. Repeat the process until the number equals `1` (happy) or it loops endlessly in a cycle which does not include `1`.
3. Those numbers for which this process **ends in 1** are happy.

Return `True` if `n` is a happy number, and `False` if not.

## Constraints

- `1 <= n <= 2^31 - 1`

## Examples

### Example 1
```
Input:  n = 19
Output: True
Explanation:
1^2 + 9^2 = 82
8^2 + 2^2 = 68
6^2 + 8^2 = 100
1^2 + 0^2 + 0^2 = 1
```

### Example 2
```
Input:  n = 2
Output: False
```

### Example 3
```
Input:  n = 1
Output: True
```

## Hints

<details><summary>Hint 1 — detect cycles</summary>
The sequence either reaches 1 or enters a cycle. Use a set of seen numbers, or Floyd's tortoise-and-hare on the "next square sum" function.
</details>

<details><summary>Hint 2 — digit squaring</summary>
You can extract digits with `n % 10` and `n //= 10` while accumulating the sum of squares.
</details>
