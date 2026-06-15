# 01. Insert Interval

- **LeetCode:** [#57](https://leetcode.com/problems/insert-interval/)
- **Difficulty:** Medium
- **Pattern:** Intervals
- **Target:** Time O(n), Space O(n)

## Problem

You are given an array of non-overlapping intervals `intervals` where `intervals[i] = [start_i, end_i]` represent the start and the end of the i-th interval and `intervals` is sorted in ascending order by `start_i`. You are also given an interval `newInterval = [start, end]` that represents the start and end of another interval.

Insert `newInterval` into `intervals` such that `intervals` is still sorted in ascending order by `start_i` and `intervals` still does not have any overlapping intervals (merge overlapping intervals if necessary).

Return `intervals` after the insertion.

## Constraints

- `0 <= intervals.length <= 10^4`
- `intervals[i].length == 2`
- `0 <= start_i <= end_i <= 10^5`
- `intervals` is sorted by `start_i` in ascending order.
- `newInterval.length == 2`
- `0 <= start <= end <= 10^5`

## Examples

### Example 1
```
Input:  intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
```

### Example 2
```
Input:  intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
```

### Example 3
```
Input:  intervals = [], newInterval = [5,7]
Output: [[5,7]]
```

## Hints

<details><summary>Hint 1 — three phases</summary>
Walk the list once: copy intervals strictly before newInterval, merge any that overlap, then copy the rest.
</details>

<details><summary>Hint 2 — merge condition</summary>
Two intervals [a,b] and [c,d] overlap iff a <= d and c <= b. Merged interval is [min(a,c), max(b,d)].
</details>
