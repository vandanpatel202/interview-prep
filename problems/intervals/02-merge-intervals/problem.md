# 02. Merge Intervals

- **LeetCode:** [#56](https://leetcode.com/problems/merge-intervals/)
- **Difficulty:** Medium
- **Pattern:** Intervals
- **Target:** Time O(n log n), Space O(n)

## Problem

Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.

## Constraints

- `1 <= intervals.length <= 10^4`
- `intervals[i].length == 2`
- `0 <= start_i <= end_i <= 10^4`

## Examples

### Example 1
```
Input:  intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
```

### Example 2
```
Input:  intervals = [[1,4],[4,5]]
Output: [[1,5]]
```

### Example 3
```
Input:  intervals = [[1,4],[0,4]]
Output: [[0,4]]
```

## Hints

<details><summary>Hint 1 — sort first</summary>
Sort by start. Then a single left-to-right sweep can decide whether to extend the last merged interval or push a new one.
</details>

<details><summary>Hint 2 — extend vs push</summary>
If the current interval's start is <= last merged interval's end, extend the end to max(last_end, cur_end). Otherwise append.
</details>
