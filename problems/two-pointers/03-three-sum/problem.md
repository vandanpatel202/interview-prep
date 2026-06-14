# 03. 3Sum

- **LeetCode:** [#15](https://leetcode.com/problems/3sum/)
- **Difficulty:** Medium
- **Pattern:** Two Pointers (after a sort)
- **Target:** Time **O(n²)**, Space O(1) extra (excluding the output)

## Problem

Given an integer array `nums`, return all the **unique** triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

The solution set must not contain duplicate triplets. Order of triplets and order within a triplet do not matter.

## Constraints

- `3 <= nums.length <= 3000`
- `-10^5 <= nums[i] <= 10^5`

## Examples

### Example 1
```
Input:  nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
```

### Example 2
```
Input:  nums = [0,1,1]
Output: []
```

### Example 3
```
Input:  nums = [0,0,0]
Output: [[0,0,0]]
```

## Hints

<details><summary>Hint 1 — sort first</summary>
Sort the array. Then for each fixed `i`, the problem reduces to "find two numbers in `nums[i+1:]` summing to `-nums[i]`" — that's Two Sum II on a sorted range.
</details>

<details><summary>Hint 2 — skip duplicates at every level</summary>
After processing index `i`, skip any later `i'` with the same value (avoids duplicate triplets). Same with the inner pointers after finding a match.
</details>

<details><summary>Hint 3 — early termination</summary>
Once the fixed `nums[i] > 0`, no further triplet can sum to 0 (everything after is ≥ `nums[i]`).
</details>
