# 04. Walls and Gates

- **LeetCode:** [#286](https://leetcode.com/problems/walls-and-gates/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(m*n), Space O(m*n)

## Problem

You are given an `m x n` grid `rooms` initialized with these three possible values:

- `-1` — a wall or obstacle.
- `0` — a gate.
- `INF` (i.e. `2^31 - 1 = 2147483647`) — an empty room.

Fill each empty room with the distance to its **nearest gate**. If it is impossible to reach a gate, leave the value as `INF`. Modify the grid **in place**.

## Constraints

- `m == rooms.length`
- `n == rooms[i].length`
- `1 <= m, n <= 250`
- `rooms[i][j]` is `-1`, `0`, or `2^31 - 1`.

## Examples

### Example 1
```
Input:  rooms = [
  [INF, -1,  0,  INF],
  [INF, INF, INF, -1],
  [INF, -1,  INF, -1],
  [0,   -1,  INF, INF]
]
Output: [
  [3, -1,  0,  1],
  [2,  2,  1, -1],
  [1, -1,  2, -1],
  [0, -1,  3,  4]
]
```

### Example 2
```
Input:  rooms = [[-1]]
Output: [[-1]]
```

### Example 3
```
Input:  rooms = [[2147483647, -1, 2147483647]]
Output: [[2147483647, -1, 2147483647]]
(no gate, no changes)
```

## Hints

<details><summary>Hint 1 — approach</summary>
Multi-source BFS starting from every gate simultaneously. The first time BFS reaches an empty room, it does so via the shortest path from any gate.
</details>

<details><summary>Hint 2 — initialization</summary>
Push every gate's coordinates into the queue up front, then BFS level by level. Skip walls and already-visited (non-INF) cells.
</details>
