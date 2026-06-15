# 05. Missing Number

- **LeetCode:** [#268](https://leetcode.com/problems/missing-number/)
- **Difficulty:** Easy
- **Pattern:** Bit Manipulation
- **Target:** Time O(n), Space O(1)

## Problem

Given an array `nums` containing `n` distinct numbers in the range `[0, n]`, return the only number in the range that is missing from the array.

## Constraints

- `n == nums.length`
- `1 <= n <= 10^4`
- `0 <= nums[i] <= n`
- All numbers of `nums` are unique.

## Examples

### Example 1
```
Input:  nums = [3,0,1]
Output: 2
```

### Example 2
```
Input:  nums = [0,1]
Output: 2
```

### Example 3
```
Input:  nums = [9,6,4,2,3,5,7,0,1]
Output: 8
```

## Hints

<details><summary>Hint 1 — Gauss sum</summary>
The expected sum of `0..n` is `n*(n+1)/2`. Subtract the actual sum.
</details>

<details><summary>Hint 2 — XOR trick</summary>
XOR all indices `0..n` with all elements; duplicates cancel and the missing value remains.
</details>
