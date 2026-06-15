# 03. Jump Game II

- **LeetCode:** [#45](https://leetcode.com/problems/jump-game-ii/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1)

## Problem

You are given a 0-indexed array of integers `nums` of length `n`. You start at index 0. Each `nums[i]` represents the maximum length of a forward jump from `i`. Return the minimum number of jumps to reach `nums[n - 1]`. It is guaranteed you can reach the last index.

## Constraints

- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 1000`
- It's guaranteed you can reach `nums[n - 1]`.

## Examples

### Example 1
```
Input:  nums = [2,3,1,1,4]
Output: 2
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.
```

### Example 2
```
Input:  nums = [2,3,0,1,4]
Output: 2
```

### Example 3
```
Input:  nums = [1]
Output: 0
```

## Hints

<details><summary>Hint 1 — BFS view</summary>
Think of each jump as a BFS level. Within one jump, you can reach any index in some window; expand the window to the farthest reachable so far.
</details>

<details><summary>Hint 2 — two pointers</summary>
Track `currentEnd` (end of current jump's reach) and `farthest` (max reach seen). When `i == currentEnd`, increment jumps and set `currentEnd = farthest`.
</details>
