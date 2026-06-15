# 07. Median of Two Sorted Arrays

- **LeetCode:** [#4](https://leetcode.com/problems/median-of-two-sorted-arrays/)
- **Difficulty:** Hard
- **Pattern:** Binary Search
- **Target:** Time O(log(min(m, n))), Space O(1)

## Problem

Given two sorted arrays `nums1` and `nums2` of size `m` and `n` respectively, return **the median** of the two sorted arrays.

The overall run time complexity should be `O(log (m+n))`.

## Constraints

- `nums1.length == m`
- `nums2.length == n`
- `0 <= m <= 1000`
- `0 <= n <= 1000`
- `1 <= m + n <= 2000`
- `-10^6 <= nums1[i], nums2[i] <= 10^6`

## Examples

### Example 1
```
Input:  nums1 = [1,3], nums2 = [2]
Output: 2.00000
Explanation: merged array = [1,2,3], median = 2.
```

### Example 2
```
Input:  nums1 = [1,2], nums2 = [3,4]
Output: 2.50000
Explanation: merged array = [1,2,3,4], median = (2 + 3) / 2 = 2.5.
```

### Example 3
```
Input:  nums1 = [], nums2 = [1]
Output: 1.00000
```

## Hints

<details><summary>Hint 1 — partition the smaller array</summary>
Binary search a partition of the smaller array into left/right halves of sizes that, combined with a complementary partition of the larger array, total `(m+n+1)//2` on the left. Adjust until `max(left)` ≤ `min(right)` across both arrays.
</details>

<details><summary>Hint 2 — sentinels for empty halves</summary>
Use `-inf` and `+inf` for partition boundaries that fall off the ends of either array — that way the comparisons "max left ≤ min right" work uniformly.
</details>
