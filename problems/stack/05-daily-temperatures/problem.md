# 05. Daily Temperatures

- **LeetCode:** [#739](https://leetcode.com/problems/daily-temperatures/)
- **Difficulty:** Medium
- **Pattern:** Monotonic Stack
- **Target:** Time O(n), Space O(n)

## Problem

Given an array of integers `temperatures` representing the daily temperatures, return an array `answer` such that `answer[i]` is the number of days you have to wait after the `i`-th day to get a **warmer** temperature. If there is no future day for which this is possible, keep `answer[i] == 0`.

## Constraints

- `1 <= temperatures.length <= 10^5`
- `30 <= temperatures[i] <= 100`

## Examples

### Example 1
```
Input:  temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
```

### Example 2
```
Input:  temperatures = [30,40,50,60]
Output: [1,1,1,0]
```

### Example 3
```
Input:  temperatures = [30,60,90]
Output: [1,1,0]
```

## Hints

<details><summary>Hint 1 — approach</summary>
For each day, you need the index of the next warmer day. Brute force is O(n^2); a monotonic stack gets O(n).
</details>

<details><summary>Hint 2 — stack contents</summary>
Keep a stack of indices whose answers are still unknown, where temperatures at those indices are strictly decreasing. When today is warmer than the top, today resolves it.
</details>
