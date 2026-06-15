# 04. Meeting Rooms

- **LeetCode:** [#252](https://leetcode.com/problems/meeting-rooms/)
- **Difficulty:** Easy
- **Pattern:** Intervals
- **Target:** Time O(n log n), Space O(1)

## Problem

Given an array of meeting time `intervals` where `intervals[i] = [start_i, end_i]`, determine if a person could attend all meetings.

A person can attend two meetings that touch at a single point (e.g., one ends at 5 and the next starts at 5).

## Constraints

- `0 <= intervals.length <= 10^4`
- `intervals[i].length == 2`
- `0 <= start_i < end_i <= 10^6`

## Examples

### Example 1
```
Input:  intervals = [[0,30],[5,10],[15,20]]
Output: false
```

### Example 2
```
Input:  intervals = [[7,10],[2,4]]
Output: true
```

### Example 3
```
Input:  intervals = []
Output: true
```

## Hints

<details><summary>Hint 1 — sort by start</summary>
After sorting by start time, conflicts can only occur between adjacent meetings.
</details>

<details><summary>Hint 2 — adjacent check</summary>
For each consecutive pair, the later meeting's start must be >= the earlier meeting's end. Otherwise return false.
</details>
