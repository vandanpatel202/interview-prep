# 09. Maximum Product Subarray

- **LeetCode:** [#152](https://leetcode.com/problems/maximum-product-subarray/)
- **Difficulty:** Medium
- **Pattern:** 1-D DP
- **Target:** Time O(n), Space O(1)

## Problem

Given an integer array `nums`, find a **contiguous non-empty subarray** within the array that has the largest product, and return the product. The answer is guaranteed to fit in a 32-bit integer.

## Constraints

- `1 <= nums.length <= 2 * 10^4`
- `-10 <= nums[i] <= 10`
- The product of any prefix or suffix of `nums` is guaranteed to fit in a 32-bit integer.

## Examples

### Example 1
```
Input:  nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] gives product 6.
```

### Example 2
```
Input:  nums = [-2,0,-1]
Output: 0
Explanation: [-2,-1] is not contiguous in this array? Actually subarrays: [-2]=-2, [0]=0, [-1]=-1, [-2,0]=0, [0,-1]=0, [-2,0,-1]=0 — max is 0.
```

### Example 3
```
Input:  nums = [-2,3,-4]
Output: 24
Explanation: The whole array: -2 * 3 * -4 = 24.
```

## Hints

<details><summary>Hint 1 — track both extremes</summary>
A large negative times a negative can become the new max. Maintain both the running max and running min product ending at the current index.
</details>

<details><summary>Hint 2 — transition</summary>
At each step, the new max/min comes from one of: `nums[i]`, `max_so_far * nums[i]`, `min_so_far * nums[i]`.
</details>
