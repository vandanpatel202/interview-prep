# 12. Partition Equal Subset Sum

- **LeetCode:** [#416](https://leetcode.com/problems/partition-equal-subset-sum/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n * sum), Space O(sum)

## Problem

Given a non-empty integer array `nums`, return `true` if the array can be partitioned into two subsets such that the sum of the elements in both subsets is equal, and `false` otherwise.

## Constraints

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`

## Examples

### Example 1
```
Input:  nums = [1,5,11,5]
Output: true
Explanation: [1,5,5] and [11] both sum to 11.
```

### Example 2
```
Input:  nums = [1,2,3,5]
Output: false
Explanation: Cannot split into two equal-sum subsets.
```

### Example 3
```
Input:  nums = [2,2,1,1]
Output: true
Explanation: [2,1] and [2,1].
```

## Hints

<details><summary>Hint 1 — reduce to subset-sum</summary>
If `total` is odd, return `false`. Otherwise the question becomes: "is there a subset that sums to `total / 2`?"
</details>

<details><summary>Hint 2 — 1-D bitset DP</summary>
Maintain a boolean array `dp[0..target]` where `dp[x]` = "some subset sums to x". For each num, update `dp[x] = dp[x] or dp[x - num]`, iterating `x` from `target` down to `num` to avoid reusing the same item.
</details>
