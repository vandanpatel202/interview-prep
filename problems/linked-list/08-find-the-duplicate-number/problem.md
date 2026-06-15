# 08. Find the Duplicate Number

- **LeetCode:** [#287](https://leetcode.com/problems/find-the-duplicate-number/)
- **Difficulty:** Medium
- **Pattern:** Linked List (Floyd's cycle detection on index graph)
- **Target:** Time O(n), Space O(1)

## Problem

Given an array of integers `nums` containing `n + 1` integers where each integer
is in the range `[1, n]` inclusive, there is **only one repeated number** in
`nums`. Return *this repeated number*.

You must solve the problem **without modifying the array `nums`** and use only
constant extra space.

## Constraints

- `1 <= n <= 10^5`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- All the integers in `nums` appear only once except for precisely one integer
  which appears two or more times.

## Examples

### Example 1
```
Input:  nums = [1,3,4,2,2]
Output: 2
```

### Example 2
```
Input:  nums = [3,1,3,4,2]
Output: 3
```

### Example 3
```
Input:  nums = [3,3,3,3,3]
Output: 3
```

## Hints

<details><summary>Hint 1 — view nums as a linked list</summary>
Treat each index `i` as a node and `nums[i]` as the pointer to the next node.
Because some value appears twice, two indices point into the same node — that's
the entry of a cycle.
</details>

<details><summary>Hint 2 — Floyd's cycle detection</summary>
Phase 1: advance slow by `nums[slow]` and fast by `nums[nums[fast]]` until they
meet. Phase 2: reset slow to 0, advance both one step at a time; they meet at
the duplicate.
</details>
