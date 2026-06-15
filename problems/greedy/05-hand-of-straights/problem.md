# 05. Hand of Straights

- **LeetCode:** [#846](https://leetcode.com/problems/hand-of-straights/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n log n), Space O(n)

## Problem

Alice has some number of cards and she wants to rearrange them into groups so that each group is of size `groupSize`, and consists of `groupSize` consecutive cards. Given an integer array `hand` where `hand[i]` is the value on the `i`th card and an integer `groupSize`, return `true` if she can rearrange the cards, or `false` otherwise.

## Constraints

- `1 <= hand.length <= 10^4`
- `0 <= hand[i] <= 10^9`
- `1 <= groupSize <= hand.length`

## Examples

### Example 1
```
Input:  hand = [1,2,3,6,2,3,4,7,8], groupSize = 3
Output: true
Explanation: [1,2,3], [2,3,4], [6,7,8].
```

### Example 2
```
Input:  hand = [1,2,3,4,5], groupSize = 4
Output: false
```

### Example 3
```
Input:  hand = [8,10,12], groupSize = 3
Output: false
```

## Hints

<details><summary>Hint 1 — anchor on the smallest</summary>
The smallest remaining card must start a group. Try to peel off `[min, min+1, ..., min+groupSize-1]`.
</details>

<details><summary>Hint 2 — data structure</summary>
A Counter (multiset) plus a min-heap (or sorted unique keys) lets you find and decrement the smallest card efficiently.
</details>
