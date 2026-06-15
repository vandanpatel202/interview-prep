# 06. Minimum Interval to Include Each Query

- **LeetCode:** [#1851](https://leetcode.com/problems/minimum-interval-to-include-each-query/)
- **Difficulty:** Hard
- **Pattern:** Intervals
- **Target:** Time O((n + q) log (n + q)), Space O(n + q)

## Problem

You are given a 2D integer array `intervals`, where `intervals[i] = [left_i, right_i]` describes the i-th interval starting at `left_i` and ending at `right_i` (inclusive). The size of an interval is defined as `right_i - left_i + 1`.

You are also given an integer array `queries`. The answer to the j-th query is the size of the smallest interval `i` such that `left_i <= queries[j] <= right_i`. If no such interval exists, the answer is `-1`.

Return an array containing the answers to the queries.

## Constraints

- `1 <= intervals.length <= 10^5`
- `1 <= queries.length <= 10^5`
- `intervals[i].length == 2`
- `1 <= left_i <= right_i <= 10^7`
- `1 <= queries[j] <= 10^7`

## Examples

### Example 1
```
Input:  intervals = [[1,4],[2,4],[3,6],[4,4]], queries = [2,3,4,5]
Output: [3,3,1,4]
```

### Example 2
```
Input:  intervals = [[2,3],[2,5],[1,8],[20,25]], queries = [2,19,5,22]
Output: [2,-1,4,6]
```

### Example 3
```
Input:  intervals = [[1,10]], queries = [1,10,11]
Output: [10,10,-1]
```

## Hints

<details><summary>Hint 1 — process queries offline</summary>
Sort queries (remembering original indices) and sort intervals by left. As you advance the query pointer, push every interval whose left <= query into a min-heap keyed by interval size.
</details>

<details><summary>Hint 2 — discard stale intervals</summary>
Before answering each query, pop heap entries whose right < query — those can't contain it. The heap top is then the smallest interval containing the query.
</details>
