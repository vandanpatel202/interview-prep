# 01. Single Number

- **LeetCode:** [#136](https://leetcode.com/problems/single-number/)
- **Difficulty:** Easy
- **Pattern:** Bit Manipulation
- **Target:** Time O(n), Space O(1)

## Problem

Given a non-empty array of integers `nums`, every element appears **twice** except for one. Find that single element. You must implement a solution with linear runtime complexity and use only constant extra space.

## Constraints

- `1 <= nums.length <= 3 * 10^4`
- `-3 * 10^4 <= nums[i] <= 3 * 10^4`
- Each element appears twice except for one which appears once.

## Examples

### Example 1
```
Input:  nums = [2,2,1]
Output: 1
```

### Example 2
```
Input:  nums = [4,1,2,1,2]
Output: 4
```

### Example 3
```
Input:  nums = [1]
Output: 1
```

## Hints

<details><summary>Hint 1 — property</summary>
What operation cancels a value out when you see it twice?
</details>

<details><summary>Hint 2 — XOR</summary>
`a ^ a == 0` and `a ^ 0 == a`. XOR-ing every element leaves only the unpaired one.
</details>
