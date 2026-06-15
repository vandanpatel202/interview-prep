# 05. Combination Sum II

- **LeetCode:** [#40](https://leetcode.com/problems/combination-sum-ii/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(2^n), Space O(n)

## Problem

Given a collection of candidate numbers (`candidates`) and a target number (`target`), find all unique combinations in `candidates` where the candidate numbers sum to `target`. Each number in `candidates` may only be used **once** in the combination. The solution set must not contain duplicate combinations.

## Constraints

- `1 <= candidates.length <= 100`
- `1 <= candidates[i] <= 50`
- `1 <= target <= 30`

## Examples

### Example 1
```
Input:  candidates = [10,1,2,7,6,1,5], target = 8
Output: [[1,1,6],[1,2,5],[1,7],[2,6]]
```

### Example 2
```
Input:  candidates = [2,5,2,1,2], target = 5
Output: [[1,2,2],[5]]
```

### Example 3
```
Input:  candidates = [1,1,1], target = 2
Output: [[1,1]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Sort `candidates`. Backtrack with a `start` index that always advances by 1 (each item used at most once). Track `remaining` and prune when negative.
</details>

<details><summary>Hint 2 — dedup at each level</summary>
At each recursion level, skip `candidates[i]` if `i > start and candidates[i] == candidates[i-1]`. This is the same duplicate-skip trick as Subsets II.
</details>
