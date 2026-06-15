# 04. House Robber II

- **LeetCode:** [#213](https://leetcode.com/problems/house-robber-ii/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n), Space O(1)

## Problem

You are a robber planning to rob houses arranged in a **circle** — the first and last houses are adjacent. Adjacent houses have connected security systems, so robbing two in a row triggers the alarm. Given `nums[i]` (money at house `i`), return the maximum money you can rob without alerting the police.

## Constraints

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 1000`

## Examples

### Example 1
```
Input:  nums = [2,3,2]
Output: 3
Explanation: You cannot rob both house 0 and house 2 (they're adjacent in the circle).
```

### Example 2
```
Input:  nums = [1,2,3,1]
Output: 4
Explanation: Rob house 0 (1) and house 2 (3).
```

### Example 3
```
Input:  nums = [1,2,3]
Output: 3
```

## Hints

<details><summary>Hint 1 — reduce to linear</summary>
The first and last houses can't both be robbed. Solve two linear House Robber problems: one on `nums[0:n-1]` and one on `nums[1:n]`, take the max.
</details>

<details><summary>Hint 2 — base case</summary>
Handle `len(nums) == 1` separately so neither slice is empty.
</details>
