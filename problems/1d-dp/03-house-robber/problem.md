# 03. House Robber

- **LeetCode:** [#198](https://leetcode.com/problems/house-robber/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n), Space O(1)

## Problem

You are a robber planning to rob houses along a street. Each house has a stash of money `nums[i]`, but adjacent houses have connected security systems — robbing two adjacent houses triggers the alarm. Return the maximum amount of money you can rob without alerting the police.

## Constraints

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 400`

## Examples

### Example 1
```
Input:  nums = [1,2,3,1]
Output: 4
Explanation: Rob house 0 (1) and house 2 (3).
```

### Example 2
```
Input:  nums = [2,7,9,3,1]
Output: 12
Explanation: Rob house 0 (2), house 2 (9), and house 4 (1).
```

### Example 3
```
Input:  nums = [2,1,1,2]
Output: 4
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
At each house decide: skip it (`dp[i-1]`) or rob it (`dp[i-2] + nums[i]`). Take the max.
</details>

<details><summary>Hint 2 — space</summary>
You only need the last two `dp` values — keep two rolling variables.
</details>
