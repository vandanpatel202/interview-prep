# 06. Sliding Window Maximum

- **LeetCode:** [#239](https://leetcode.com/problems/sliding-window-maximum/)
- **Difficulty:** Hard
- **Pattern:** Sliding Window
- **Target:** Time O(n), Space O(k)

## Problem

You are given an array of integers `nums`, and there is a sliding window of size `k` which is moving from the very left of the array to the very right. You can only see the `k` numbers in the window. Each time the sliding window moves right by one position. Return the **max sliding window** — the maximum value inside each window position.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `1 <= k <= nums.length`

## Examples

### Example 1
```
Input:  nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
Explanation:
Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7      3
 1 [3  -1  -3] 5  3  6  7      3
 1  3 [-1  -3  5] 3  6  7      5
 1  3  -1 [-3  5  3] 6  7      5
 1  3  -1  -3 [5  3  6] 7      6
 1  3  -1  -3  5 [3  6  7]     7
```

### Example 2
```
Input:  nums = [1], k = 1
Output: [1]
```

### Example 3
```
Input:  nums = [1,-1], k = 1
Output: [1,-1]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Maintain a monotonic decreasing deque of **indices**. Before pushing `nums[i]`, pop indices from the back whose values are `<= nums[i]` — they can never be the max while `nums[i]` is in the window. The front is always the current window's max.
</details>

<details><summary>Hint 2 — window bookkeeping</summary>
After pushing, evict the front if it has slid out of the window (`front_index <= i - k`). Once `i >= k - 1`, record `nums[deque.front()]` as the answer for this window.
</details>
