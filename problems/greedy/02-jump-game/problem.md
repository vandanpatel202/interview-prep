# 02. Jump Game

- **LeetCode:** [#55](https://leetcode.com/problems/jump-game/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1)

## Problem

You are given an integer array `nums`. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position. Return `true` if you can reach the last index, or `false` otherwise.

## Constraints

- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 10^5`

## Examples

### Example 1
```
Input:  nums = [2,3,1,1,4]
Output: true
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.
```

### Example 2
```
Input:  nums = [3,2,1,0,4]
Output: false
Explanation: You will always arrive at index 3 with max jump of 0.
```

### Example 3
```
Input:  nums = [0]
Output: true
```

## Hints

<details><summary>Hint 1 — track reachability</summary>
As you walk left-to-right, keep the farthest index reachable so far. If `i` exceeds it, you're stuck.
</details>

<details><summary>Hint 2 — alternative</summary>
You can also walk right-to-left: track the leftmost index from which the goal is reachable, then check if it ends at 0.
</details>
