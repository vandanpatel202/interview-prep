# 11. Longest Increasing Subsequence

- **LeetCode:** [#300](https://leetcode.com/problems/longest-increasing-subsequence/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n log n) ideal (O(n^2) DP acceptable), Space O(n)

## Problem

Given an integer array `nums`, return the length of the longest **strictly increasing subsequence**. A subsequence is derived by deleting some or no elements without changing the order of the remaining elements.

## Constraints

- `1 <= nums.length <= 2500`
- `-10^4 <= nums[i] <= 10^4`

## Examples

### Example 1
```
Input:  nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: One LIS is [2,3,7,101].
```

### Example 2
```
Input:  nums = [0,1,0,3,2,3]
Output: 4
```

### Example 3
```
Input:  nums = [7,7,7,7,7,7,7]
Output: 1
```

## Hints

<details><summary>Hint 1 — O(n^2) DP</summary>
Let `dp[i]` be the length of the LIS ending at index `i`. For each `i`, look at every `j < i`: if `nums[j] < nums[i]`, then `dp[i] = max(dp[i], dp[j] + 1)`.
</details>

<details><summary>Hint 2 — O(n log n) patience</summary>
Maintain a `tails` array where `tails[k]` is the smallest possible tail of an increasing subsequence of length `k+1`. For each num, binary-search for its insert position.
</details>
