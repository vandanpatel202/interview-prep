# 08. Coin Change

- **LeetCode:** [#322](https://leetcode.com/problems/coin-change/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(amount * len(coins)), Space O(amount)

## Problem

You are given an integer array `coins` representing coins of different denominations and an integer `amount` representing a total amount of money. Return the **fewest number of coins** that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return `-1`. You may assume an infinite supply of each kind of coin.

## Constraints

- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`

## Examples

### Example 1
```
Input:  coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1.
```

### Example 2
```
Input:  coins = [2], amount = 3
Output: -1
```

### Example 3
```
Input:  coins = [1], amount = 0
Output: 0
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
Let `dp[x]` be the fewest coins to make amount `x`. Then `dp[x] = min(dp[x - c] + 1)` over all coins `c` where `x - c >= 0`.
</details>

<details><summary>Hint 2 — base & sentinel</summary>
`dp[0] = 0`. Initialize the rest to `amount + 1` (an unreachable sentinel); if `dp[amount]` is still the sentinel at the end, return `-1`.
</details>
