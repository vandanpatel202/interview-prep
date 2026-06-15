# 04. Coin Change II

- **LeetCode:** [#518](https://leetcode.com/problems/coin-change-ii/)
- **Difficulty:** Medium
- **Pattern:** 2-D DP (unbounded knapsack)
- **Target:** Time O(amount * len(coins)), Space O(amount)

## Problem

You are given an integer array `coins` representing coins of different denominations and an integer `amount` representing a total amount of money.

Return the **number of combinations** that make up that amount. If that amount of money cannot be made up by any combination of the coins, return `0`.

You may assume that you have an infinite number of each kind of coin.

The answer is guaranteed to fit into a signed 32-bit integer.

## Constraints

- `1 <= coins.length <= 300`
- `1 <= coins[i] <= 5000`
- All the values of `coins` are unique.
- `0 <= amount <= 5000`

## Examples

### Example 1
```
Input:  amount = 5, coins = [1,2,5]
Output: 4
Explanation: 5=5, 5=2+2+1, 5=2+1+1+1, 5=1+1+1+1+1
```

### Example 2
```
Input:  amount = 3, coins = [2]
Output: 0
```

### Example 3
```
Input:  amount = 10, coins = [10]
Output: 1
```

## Hints

<details><summary>Hint 1 — outer loop</summary>
Iterate coins on the outer loop so each coin is only "added" once per state — this counts combinations rather than permutations.
</details>

<details><summary>Hint 2 — recurrence</summary>
dp[a] += dp[a - coin] for each coin, for a from coin to amount. Initialize dp[0] = 1.
</details>
