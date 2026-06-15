# 03. Permutations

- **LeetCode:** [#46](https://leetcode.com/problems/permutations/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(n * n!), Space O(n)

## Problem

Given an array `nums` of **distinct** integers, return all the possible permutations. You can return the answer in any order.

## Constraints

- `1 <= nums.length <= 6`
- `-10 <= nums[i] <= 10`
- All the integers of `nums` are **unique**.

## Examples

### Example 1
```
Input:  nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

### Example 2
```
Input:  nums = [0,1]
Output: [[0,1],[1,0]]
```

### Example 3
```
Input:  nums = [1]
Output: [[1]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Backtrack with a `used` set (or boolean array). At each level, try every element not yet used; recurse; then unmark.
</details>

<details><summary>Hint 2 — inner order matters</summary>
Unlike subsets, the order **inside** each permutation matters — `[1,2,3]` and `[3,2,1]` are different permutations. Compare outer lists order-insensitively, but do NOT sort inner lists.
</details>
