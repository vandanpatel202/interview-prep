# 03. Two Sum

- **LeetCode:** [#1](https://leetcode.com/problems/two-sum/)
- **Difficulty:** Easy
- **Pattern:** Arrays & Hashing
- **Target:** Time O(n), Space O(n)

## Problem

Given an array of integers `nums` and an integer `target`, return the **indices** of the two numbers that add up to `target`. You may assume each input has exactly one solution and may not use the same element twice. Return the answer in any order.

## Constraints

- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Exactly one valid answer exists.

## Examples

### Example 1
```
Input:  nums = [2,7,11,15], target = 9
Output: [0,1]
```

### Example 2
```
Input:  nums = [3,2,4], target = 6
Output: [1,2]
```

### Example 3
```
Input:  nums = [3,3], target = 6
Output: [0,1]
```

## Hints

<details><summary>Hint 1 — approach</summary>
For each number, ask: "have I already seen the complement (target - num)?"
</details>

<details><summary>Hint 2 — data structure</summary>
A hashmap from value → index lets you answer that in O(1).
</details>
