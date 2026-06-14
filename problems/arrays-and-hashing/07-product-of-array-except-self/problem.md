# 07. Product of Array Except Self

- **LeetCode:** [#238](https://leetcode.com/problems/product-of-array-except-self/)
- **Difficulty:** Medium
- **Pattern:** Arrays & Hashing (prefix products)
- **Target:** Time O(n), Space O(1) extra (output array doesn't count). **No division allowed.**

## Problem

Given an integer array `nums`, return an array `answer` such that `answer[i]` is the product of all elements of `nums` except `nums[i]`. Each prefix and suffix product is guaranteed to fit in a 32-bit integer.

## Constraints

- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- The product of any prefix or suffix of `nums` is guaranteed to fit in a **32-bit** integer.
- **Must run in O(n) without using division.**

## Examples

### Example 1
```
Input:  nums = [1,2,3,4]
Output: [24,12,8,6]
```

### Example 2
```
Input:  nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
```

## Hints

<details><summary>Hint 1 — prefix and suffix</summary>
For index `i`, the answer is `(product of nums[0..i-1]) * (product of nums[i+1..end])`. Compute prefixes left-to-right, then multiply by suffixes right-to-left.
</details>

<details><summary>Hint 2 — O(1) extra space</summary>
Write the prefix products directly into the output array, then sweep right-to-left maintaining a running suffix product.
</details>
