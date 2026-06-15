# 04. Subsets II

- **LeetCode:** [#90](https://leetcode.com/problems/subsets-ii/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(n * 2^n), Space O(n)

## Problem

Given an integer array `nums` that may contain **duplicates**, return all possible **subsets** (the power set). The solution set must **not** contain duplicate subsets. Return the solution in any order.

## Constraints

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`

## Examples

### Example 1
```
Input:  nums = [1,2,2]
Output: [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

### Example 2
```
Input:  nums = [0]
Output: [[],[0]]
```

### Example 3
```
Input:  nums = [4,4,4,1,4]
Output: [[],[1],[1,4],[1,4,4],[1,4,4,4],[1,4,4,4,4],[4],[4,4],[4,4,4],[4,4,4,4]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Sort `nums` first so duplicates sit next to each other. Backtrack over indices; at each level skip a value that equals the previous one **unless** it's the first choice at this level.
</details>

<details><summary>Hint 2 — duplicate skip rule</summary>
Within the for-loop at level `start`, skip `nums[i]` if `i > start and nums[i] == nums[i-1]`. This guarantees each "shape" of subset is generated exactly once.
</details>
