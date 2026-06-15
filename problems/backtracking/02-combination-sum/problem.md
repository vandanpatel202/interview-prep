# 02. Combination Sum

- **LeetCode:** [#39](https://leetcode.com/problems/combination-sum/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(N^(T/M + 1)) where T=target, M=min candidate; Space O(T/M)

## Problem

Given an array of **distinct** integers `candidates` and a target integer `target`, return a list of all **unique combinations** of `candidates` where the chosen numbers sum to `target`. You may return the combinations in any order. The **same** number may be chosen from `candidates` an **unlimited** number of times. Two combinations are unique if the frequency of at least one of the chosen numbers is different.

## Constraints

- `1 <= candidates.length <= 30`
- `2 <= candidates[i] <= 40`
- All elements of `candidates` are distinct.
- `1 <= target <= 40`

## Examples

### Example 1
```
Input:  candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
```

### Example 2
```
Input:  candidates = [2,3,5], target = 8
Output: [[2,2,2,2],[2,3,3],[3,5]]
```

### Example 3
```
Input:  candidates = [2], target = 1
Output: []
```

## Hints

<details><summary>Hint 1 — approach</summary>
Backtrack with a `start` index so you can reuse the current candidate. Recurse with the same `start` (reuse allowed) and `start + 1` (move on).
</details>

<details><summary>Hint 2 — pruning</summary>
Track `remaining = target - sum(path)`. If `remaining < 0` prune; if `remaining == 0` record a copy of `path`. Sorting candidates first lets you break out of the loop early when the candidate exceeds `remaining`.
</details>
