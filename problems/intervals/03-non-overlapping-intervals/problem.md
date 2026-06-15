# 03. Non-Overlapping Intervals

- **LeetCode:** [#435](https://leetcode.com/problems/non-overlapping-intervals/)
- **Difficulty:** Medium
- **Pattern:** Intervals
- **Target:** Time O(n log n), Space O(1)

## Problem

Given an array of intervals `intervals` where `intervals[i] = [start_i, end_i]`, return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

Note that intervals which only touch at a point are non-overlapping. For example, `[1, 2]` and `[2, 3]` are non-overlapping.

## Constraints

- `1 <= intervals.length <= 10^5`
- `intervals[i].length == 2`
- `-5 * 10^4 <= start_i < end_i <= 5 * 10^4`

## Examples

### Example 1
```
Input:  intervals = [[1,2],[2,3],[3,4],[1,3]]
Output: 1
Explanation: Remove [1,3] and the rest are non-overlapping.
```

### Example 2
```
Input:  intervals = [[1,2],[1,2],[1,2]]
Output: 2
```

### Example 3
```
Input:  intervals = [[1,2],[2,3]]
Output: 0
```

## Hints

<details><summary>Hint 1 — greedy on end time</summary>
Sort by end time. Always keep the interval that ends earliest among compatible options; this leaves room for the most future picks.
</details>

<details><summary>Hint 2 — count overlaps</summary>
Track the last kept end. If the next interval starts before it, that interval must be removed; otherwise keep it and update the last end.
</details>
