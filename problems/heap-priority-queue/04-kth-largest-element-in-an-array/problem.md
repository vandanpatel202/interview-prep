# 04. Kth Largest Element in an Array

- **LeetCode:** [#215](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- **Difficulty:** Medium
- **Pattern:** Heap / Priority Queue
- **Target:** Time O(n log k) (heap) or O(n) average (quickselect), Space O(k) / O(1)

## Problem

Given an integer array `nums` and an integer `k`, return the **k-th largest element** in the array.

Note that it is the k-th largest element in sorted order, not the k-th distinct element. Can you solve it without sorting?

## Constraints

- `1 <= k <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Examples

### Example 1
```
Input:  nums = [3,2,1,5,6,4], k = 2
Output: 5
```

### Example 2
```
Input:  nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
```

### Example 3
```
Input:  nums = [1], k = 1
Output: 1
```

## Hints

<details><summary>Hint 1 — approach</summary>
Keep a min-heap of size `k`: push every value, evict the smallest when size > k. The root is the answer.
</details>

<details><summary>Hint 2 — faster</summary>
Quickselect (Hoare partition) finds the k-th order statistic in O(n) average without keeping a sorted heap.
</details>
