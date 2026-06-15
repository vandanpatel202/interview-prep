# 02. Last Stone Weight

- **LeetCode:** [#1046](https://leetcode.com/problems/last-stone-weight/)
- **Difficulty:** Easy
- **Pattern:** Heap / Priority Queue
- **Target:** Time O(n log n), Space O(n)

## Problem

You are given an array of integers `stones` where `stones[i]` is the weight of the i-th stone. We are playing a game with the stones. On each turn, we choose the **two heaviest** stones and smash them together. Suppose the heaviest two stones have weights `x` and `y` with `x <= y`. The result of this smash is:

- If `x == y`, both stones are destroyed.
- If `x != y`, the stone of weight `x` is destroyed, and the stone of weight `y` has new weight `y - x`.

At the end of the game, **at most one** stone remains. Return the weight of the last remaining stone. If there are no stones left, return `0`.

## Constraints

- `1 <= stones.length <= 30`
- `1 <= stones[i] <= 1000`

## Examples

### Example 1
```
Input:  stones = [2,7,4,1,8,1]
Output: 1
Explanation: 8 & 7 -> 1; stones = [2,4,1,1,1]; 4 & 2 -> 2; [2,1,1,1]; 2 & 1 -> 1; [1,1,1]; 1 & 1 -> 0; [1]. Last stone has weight 1.
```

### Example 2
```
Input:  stones = [1]
Output: 1
```

### Example 3
```
Input:  stones = [2,2]
Output: 0
```

## Hints

<details><summary>Hint 1 — approach</summary>
At every step you need the two largest weights — that screams max-heap.
</details>

<details><summary>Hint 2 — implementation</summary>
Python's `heapq` is a min-heap; negate the values to simulate a max-heap.
</details>
