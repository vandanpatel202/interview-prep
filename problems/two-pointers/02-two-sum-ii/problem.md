# 02. Two Sum II — Input Array Is Sorted

- **LeetCode:** [#167](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
- **Difficulty:** Medium
- **Pattern:** Two Pointers (opposite ends, sorted input)
- **Target:** Time O(n), Space **O(1)** (this is the constraint that rules out a hashmap)

## Problem

Given a **1-indexed** array of integers `numbers` that is sorted in non-decreasing order, find two numbers such that they add up to `target`. Return the indices of the two numbers as a 1-indexed array `[index1, index2]`, where `1 <= index1 < index2 <= numbers.length`.

You may assume each input has **exactly one** valid solution and you may not use the same element twice. Your solution **must use only constant extra space**.

## Constraints

- `2 <= numbers.length <= 3 * 10^4`
- `-1000 <= numbers[i] <= 1000`
- `numbers` is sorted in **non-decreasing** order.
- `-1000 <= target <= 1000`
- The tests are generated so that exactly one solution exists.

## Examples

### Example 1
```
Input:  numbers = [2,7,11,15], target = 9
Output: [1,2]
```

### Example 2
```
Input:  numbers = [2,3,4], target = 6
Output: [1,3]
```

### Example 3
```
Input:  numbers = [-1,0], target = -1
Output: [1,2]
```

## Hints

<details><summary>Hint 1 — exploit the sort</summary>
The array is already sorted. A hashmap (like classic Two Sum) would work, but ignores that — and violates the O(1) space constraint.
</details>

<details><summary>Hint 2 — pointer movement rule</summary>
Pointers at both ends. If `numbers[l] + numbers[r] > target`, the right value is too big — move `r` left. If the sum is too small — move `l` right. If equal, you're done.
</details>
