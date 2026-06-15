# 02. Min Cost Climbing Stairs

- **LeetCode:** [#746](https://leetcode.com/problems/min-cost-climbing-stairs/)
- **Difficulty:** Easy
- **Pattern:** 1-D DP
- **Target:** Time O(n), Space O(1)

## Problem

You are given an integer array `cost` where `cost[i]` is the cost of the `i`-th step on a staircase. Once you pay the cost, you can climb either one or two steps. You can start from index `0` or index `1`. Return the minimum cost to reach the top of the floor (past the last index).

## Constraints

- `2 <= cost.length <= 1000`
- `0 <= cost[i] <= 999`

## Examples

### Example 1
```
Input:  cost = [10,15,20]
Output: 15
Explanation: Start at index 1, pay 15, and step over the top.
```

### Example 2
```
Input:  cost = [1,100,1,1,1,100,1,1,100,1]
Output: 6
Explanation: Skip the 100s; total = 1+1+1+1+1+1 = 6.
```

### Example 3
```
Input:  cost = [0,0,0,0]
Output: 0
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
Let `dp[i]` be the min cost to reach step `i`. Then `dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])`.
</details>

<details><summary>Hint 2 — space</summary>
Only the last two values matter — use two scalars.
</details>
