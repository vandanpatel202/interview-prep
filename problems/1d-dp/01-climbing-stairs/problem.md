# 01. Climbing Stairs

- **LeetCode:** [#70](https://leetcode.com/problems/climbing-stairs/)
- **Difficulty:** Easy
- **Pattern:** 1-D DP
- **Target:** Time O(n), Space O(1)

## Problem

You are climbing a staircase. It takes `n` steps to reach the top. Each time you can either climb `1` or `2` steps. In how many distinct ways can you climb to the top?

## Constraints

- `1 <= n <= 45`

## Examples

### Example 1
```
Input:  n = 2
Output: 2
Explanation: 1+1, or 2.
```

### Example 2
```
Input:  n = 3
Output: 3
Explanation: 1+1+1, 1+2, or 2+1.
```

### Example 3
```
Input:  n = 5
Output: 8
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
The number of ways to reach step `i` equals the ways to reach `i-1` plus the ways to reach `i-2`.
</details>

<details><summary>Hint 2 — space</summary>
You only need the last two values — keep two rolling variables instead of a full array.
</details>
