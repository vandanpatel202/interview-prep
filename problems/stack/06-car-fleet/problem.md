# 06. Car Fleet

- **LeetCode:** [#853](https://leetcode.com/problems/car-fleet/)
- **Difficulty:** Medium
- **Pattern:** Stack
- **Target:** Time O(n log n), Space O(n)

## Problem

There are `n` cars going to the same destination along a one-lane road. The destination is `target` miles away. You are given two integer arrays `position` and `speed`, both of length `n`, where `position[i]` is the position of the `i`-th car and `speed[i]` is its speed in miles per hour.

A car can never pass another car ahead of it, but it can catch up to it and then drive bumper to bumper at the same speed. The faster car slows down to match the slower one, and they form a single **car fleet**.

If a car catches up to a fleet at the destination, it is still considered as one fleet.

Return the **number of car fleets** that will arrive at the destination.

## Constraints

- `n == position.length == speed.length`
- `1 <= n <= 10^5`
- `0 < target <= 10^6`
- `0 <= position[i] < target`
- All positions are unique.
- `0 < speed[i] <= 10^6`

## Examples

### Example 1
```
Input:  target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]
Output: 3
Explanation:
- Cars at 10 (speed 2) and 8 (speed 4) become a fleet meeting at 12.
- Car at 0 (speed 1) is alone.
- Cars at 5 (speed 1) and 3 (speed 3) become a fleet meeting at 6.
```

### Example 2
```
Input:  target = 10, position = [3], speed = [3]
Output: 1
```

### Example 3
```
Input:  target = 100, position = [0,2,4], speed = [4,2,1]
Output: 1
Explanation: All three cars catch up and form one fleet.
```

## Hints

<details><summary>Hint 1 — approach</summary>
For each car, compute the time it would reach the target alone. A car only matters if it isn't caught first by a car ahead of it.
</details>

<details><summary>Hint 2 — stack</summary>
Sort cars by starting position descending. Walk from the front: maintain a stack of fleet arrival times. A car merges into the fleet ahead iff its solo time is <= the fleet's time; otherwise it starts its own fleet.
</details>
