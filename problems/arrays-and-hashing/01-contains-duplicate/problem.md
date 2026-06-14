# 01. Contains Duplicate

- **LeetCode:** [#217](https://leetcode.com/problems/contains-duplicate/)
- **Difficulty:** Easy
- **Pattern:** Arrays & Hashing
- **Target:** Time O(n), Space O(n)

## Problem

Given an integer array `nums`, return `true` if any value appears at least twice in the array, and `false` if every element is distinct.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Examples

### Example 1
```
Input:  nums = [1,2,3,1]
Output: true
```

### Example 2
```
Input:  nums = [1,2,3,4]
Output: false
```

### Example 3
```
Input:  nums = [1,1,1,3,3,4,3,2,4,2]
Output: true
```

## Hints

<details><summary>Hint 1 — approach</summary>
Track what you've seen so far. If you ever see the same value twice, you can return immediately.
</details>

<details><summary>Hint 2 — data structure</summary>
A hash set gives O(1) membership checks. Alternatively, sort the array and check adjacent pairs (O(n log n) time, O(1) extra space).
</details>
