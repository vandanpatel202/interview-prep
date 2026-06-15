# 01. Maximum Subarray

- **LeetCode:** [#53](https://leetcode.com/problems/maximum-subarray/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1)

## Problem

Given an integer array `nums`, find the contiguous subarray (containing at least one number) which has the largest sum, and return its sum.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Examples

### Example 1
```
Input:  nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: [4,-1,2,1] has the largest sum = 6.
```

### Example 2
```
Input:  nums = [1]
Output: 1
```

### Example 3
```
Input:  nums = [5,4,-1,7,8]
Output: 23
```

## Hints

<details><summary>Hint 1 — local choice</summary>
At each index, decide: extend the current running sum, or start fresh from the current element.
</details>

<details><summary>Hint 2 — Kadane</summary>
Track `current = max(num, current + num)` and `best = max(best, current)` as you scan.
</details>
