# 04. Gas Station

- **LeetCode:** [#134](https://leetcode.com/problems/gas-station/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1)

## Problem

There are `n` gas stations along a circular route, where the amount of gas at the `i`th station is `gas[i]`. You have a car with an unlimited gas tank, and it costs `cost[i]` of gas to travel from the `i`th station to the next. You begin the journey with an empty tank at one of the gas stations. Return the starting station index if you can travel around the circuit once in the clockwise direction, otherwise return `-1`. If a solution exists, it is guaranteed unique.

## Constraints

- `n == gas.length == cost.length`
- `1 <= n <= 10^5`
- `0 <= gas[i], cost[i] <= 10^4`

## Examples

### Example 1
```
Input:  gas = [1,2,3,4,5], cost = [3,4,5,1,2]
Output: 3
```

### Example 2
```
Input:  gas = [2,3,4], cost = [3,4,3]
Output: -1
```

### Example 3
```
Input:  gas = [5,1,2,3,4], cost = [4,4,1,5,1]
Output: 4
```

## Hints

<details><summary>Hint 1 — feasibility</summary>
A solution exists iff `sum(gas) >= sum(cost)`. Otherwise return -1 immediately.
</details>

<details><summary>Hint 2 — single pass</summary>
Track running tank; if it ever dips below 0 at index `i`, no station in `[start..i]` could be the answer — reset `start = i + 1` and tank to 0.
</details>
