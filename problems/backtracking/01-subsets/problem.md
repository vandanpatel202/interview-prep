# 01. Subsets

- **LeetCode:** [#78](https://leetcode.com/problems/subsets/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(n * 2^n), Space O(n)

## Problem

Given an integer array `nums` of **unique** elements, return all possible **subsets** (the power set). The solution set must not contain duplicate subsets. Return the answer in any order.

## Constraints

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`
- All the numbers of `nums` are unique.

## Examples

### Example 1
```
Input:  nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

### Example 2
```
Input:  nums = [0]
Output: [[],[0]]
```

### Example 3
```
Input:  nums = [1,2]
Output: [[],[1],[2],[1,2]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
At each index, branch into two decisions: include `nums[i]` in the current subset, or skip it. Record the current subset at every leaf (or at every node).
</details>

<details><summary>Hint 2 — backtracking shape</summary>
Pass a running `path` list down the recursion. Append/recurse/pop is the canonical backtracking pattern — remember to pop after recursing so siblings see a clean state.
</details>
