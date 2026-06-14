# 09. Longest Consecutive Sequence

- **LeetCode:** [#128](https://leetcode.com/problems/longest-consecutive-sequence/)
- **Difficulty:** Medium
- **Pattern:** Arrays & Hashing (set lookup)
- **Target:** Time **O(n)**, Space O(n). Sorting is O(n log n) and won't satisfy the follow-up.

## Problem

Given an unsorted array of integers `nums`, return the length of the longest consecutive elements sequence. The sequence elements need not be adjacent in the input — only their integer values must form a run like `n, n+1, n+2, ...`.

## Constraints

- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- **Must run in O(n) time.**

## Examples

### Example 1
```
Input:  nums = [100,4,200,1,3,2]
Output: 4
Explanation: [1,2,3,4] is the longest consecutive sequence.
```

### Example 2
```
Input:  nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
```

## Hints

<details><summary>Hint 1 — sets for O(1) lookup</summary>
Put all numbers in a set. For each number, you can check if `n-1` or `n+1` exists in O(1).
</details>

<details><summary>Hint 2 — only start counting from a "sequence start"</summary>
A number `n` is the start of a sequence iff `n-1` is **not** in the set. Only start counting from those — this makes the algorithm O(n) overall instead of O(n²).
</details>
