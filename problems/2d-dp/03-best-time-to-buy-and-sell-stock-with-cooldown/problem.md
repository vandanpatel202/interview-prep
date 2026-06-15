# 03. Best Time to Buy and Sell Stock with Cooldown

- **LeetCode:** [#309](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)
- **Difficulty:** Medium
- **Pattern:** 2-D DP (state machine)
- **Target:** Time O(n), Space O(n) (or O(1))

## Problem

You are given an array `prices` where `prices[i]` is the price of a given stock on the `i`-th day.

Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times) with the following restrictions:

- After you sell your stock, you cannot buy stock on the next day (i.e., cooldown one day).

**Note:** You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

## Constraints

- `1 <= prices.length <= 5000`
- `0 <= prices[i] <= 1000`

## Examples

### Example 1
```
Input:  prices = [1,2,3,0,2]
Output: 3
Explanation: transactions = [buy, sell, cooldown, buy, sell]
```

### Example 2
```
Input:  prices = [1]
Output: 0
```

### Example 3
```
Input:  prices = [1,2,4]
Output: 3
```

## Hints

<details><summary>Hint 1 — states</summary>
On each day you're in one of three states: holding a stock, just sold (cooldown), or idle. Track the max profit reachable in each state.
</details>

<details><summary>Hint 2 — transitions</summary>
hold[i] = max(hold[i-1], idle[i-1] - prices[i]); sold[i] = hold[i-1] + prices[i]; idle[i] = max(idle[i-1], sold[i-1]).
</details>
