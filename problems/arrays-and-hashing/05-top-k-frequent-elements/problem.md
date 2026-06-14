# 05. Top K Frequent Elements

- **LeetCode:** [#347](https://leetcode.com/problems/top-k-frequent-elements/)
- **Difficulty:** Medium
- **Pattern:** Arrays & Hashing
- **Target:** Time **better than O(n log n)** (interviewer will press on this), Space O(n)

## Problem

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements. You may return the answer in any order.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `k` is in the range `[1, number of unique elements]`.
- The answer is guaranteed to be unique.

## Examples

### Example 1
```
Input:  nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
```

### Example 2
```
Input:  nums = [1], k = 1
Output: [1]
```

## Hints

<details><summary>Hint 1 — count first</summary>
Get a `value → count` map (one pass). The question becomes: pick the `k` keys with the largest counts.
</details>

<details><summary>Hint 2 — beat sort with bucket-sort</summary>
Counts are bounded by `len(nums)`. Build buckets indexed by count and walk from high to low to collect `k` elements in O(n).
</details>
