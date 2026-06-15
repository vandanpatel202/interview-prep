# 01. Binary Search

- **LeetCode:** [#704](https://leetcode.com/problems/binary-search/)
- **Difficulty:** Easy
- **Pattern:** Binary Search
- **Target:** Time O(log n), Space O(1)

## Problem

Given an array of integers `nums` which is sorted in ascending order, and an integer `target`, write a function to search `target` in `nums`. If `target` exists, then return its index. Otherwise, return `-1`. You must write an algorithm with `O(log n)` runtime complexity.

## Constraints

- `1 <= nums.length <= 10^4`
- `-10^4 < nums[i], target < 10^4`
- All the integers in `nums` are **unique**.
- `nums` is sorted in ascending order.

## Examples

### Example 1
```
Input:  nums = [-1,0,3,5,9,12], target = 9
Output: 4
```

### Example 2
```
Input:  nums = [-1,0,3,5,9,12], target = 2
Output: -1
```

### Example 3
```
Input:  nums = [5], target = 5
Output: 0
```

## Hints

<details><summary>Hint 1 — invariant</summary>
Maintain a window `[lo, hi]` that always contains the answer if it exists. Shrink the window by half each iteration based on how the middle compares to `target`.
</details>

<details><summary>Hint 2 — overflow-safe midpoint</summary>
Use `mid = lo + (hi - lo) // 2` to avoid integer overflow concerns (harmless in Python but standard practice).
</details>
