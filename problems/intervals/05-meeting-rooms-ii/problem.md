# 05. Meeting Rooms II

- **LeetCode:** [#253](https://leetcode.com/problems/meeting-rooms-ii/)
- **Difficulty:** Medium
- **Pattern:** Intervals
- **Target:** Time O(n log n), Space O(n)

## Problem

Given an array of meeting time intervals `intervals` where `intervals[i] = [start_i, end_i]`, return the minimum number of conference rooms required.

Touching meetings (one ending exactly when another begins) can share a room.

## Constraints

- `1 <= intervals.length <= 10^4`
- `0 <= start_i < end_i <= 10^6`

## Examples

### Example 1
```
Input:  intervals = [[0,30],[5,10],[15,20]]
Output: 2
```

### Example 2
```
Input:  intervals = [[7,10],[2,4]]
Output: 1
```

### Example 3
```
Input:  intervals = [[1,5],[8,9],[8,9]]
Output: 2
```

## Hints

<details><summary>Hint 1 — min-heap of end times</summary>
Sort by start. Maintain a min-heap of end times of currently busy rooms; when starting a new meeting, free any room whose end <= current start.
</details>

<details><summary>Hint 2 — sweep line</summary>
Alternatively, separate starts and ends, sort each, and sweep: increment a counter on start, decrement on end. The peak count is the answer.
</details>
