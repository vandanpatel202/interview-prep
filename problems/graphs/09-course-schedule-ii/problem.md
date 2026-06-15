# 09. Course Schedule II

- **LeetCode:** [#210](https://leetcode.com/problems/course-schedule-ii/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(V+E), Space O(V+E)

## Problem

There are a total of `numCourses` courses you have to take, labeled from `0` to `numCourses - 1`. You are given an array `prerequisites` where `prerequisites[i] = [a_i, b_i]` indicates that you **must** take course `b_i` first if you want to take course `a_i`.

Return the ordering of courses you should take to finish all courses. If there are many valid answers, return any of them. If it is impossible to finish all courses, return an empty array.

## Constraints

- `1 <= numCourses <= 2000`
- `0 <= prerequisites.length <= numCourses * (numCourses - 1)`
- `prerequisites[i].length == 2`
- `0 <= a_i, b_i < numCourses`
- `a_i != b_i`
- All the pairs `[a_i, b_i]` are distinct.

## Examples

### Example 1
```
Input:  numCourses = 2, prerequisites = [[1,0]]
Output: [0,1]
```

### Example 2
```
Input:  numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,2,1,3]   (or [0,1,2,3], any valid topo order)
```

### Example 3
```
Input:  numCourses = 1, prerequisites = []
Output: [0]
```

## Hints

<details><summary>Hint 1 — Kahn's algorithm</summary>
Compute in-degrees. Repeatedly pull a node with in-degree 0 into the output and decrement in-degrees of its neighbors. If you can't drain everything, there's a cycle — return `[]`.
</details>

<details><summary>Hint 2 — DFS postorder</summary>
Alternatively, DFS each unvisited node; on finish, prepend to the order. Use a visiting set to detect cycles.
</details>
