# 10. Burst Balloons

- **LeetCode:** [#312](https://leetcode.com/problems/burst-balloons/)
- **Difficulty:** Hard
- **Pattern:** 2-D DP (interval DP)
- **Target:** Time O(n^3), Space O(n^2)

## Problem

You are given `n` balloons, indexed from `0` to `n - 1`. Each balloon is painted with a number on it represented by an array `nums`. You are asked to burst all the balloons.

If you burst the `i`-th balloon, you will get `nums[i - 1] * nums[i] * nums[i + 1]` coins. If `i - 1` or `i + 1` goes out of bounds of the array, then treat it as if there is a balloon with a `1` painted on it.

Return the maximum coins you can collect by bursting the balloons wisely.

## Constraints

- `n == nums.length`
- `1 <= n <= 300`
- `0 <= nums[i] <= 100`

## Examples

### Example 1
```
Input:  nums = [3,1,5,8]
Output: 167
Explanation:
nums = [3,1,5,8] -> [3,5,8] -> [3,8] -> [8] -> []
coins =  3*1*5    +  3*5*8   +  1*3*8 +  1*8*1 = 167
```

### Example 2
```
Input:  nums = [1,5]
Output: 10
```

### Example 3
```
Input:  nums = [5]
Output: 5
```

## Hints

<details><summary>Hint 1 — last balloon</summary>
Instead of asking which balloon to burst first, ask which balloon in a range is burst **last**. That balloon is multiplied by the boundary values (not other balloons in the range).
</details>

<details><summary>Hint 2 — interval DP</summary>
Pad nums with 1s on both ends. Let dp[l][r] = max coins from bursting all balloons strictly between l and r. dp[l][r] = max over k in (l, r) of dp[l][k] + dp[k][r] + nums[l]*nums[k]*nums[r].
</details>
