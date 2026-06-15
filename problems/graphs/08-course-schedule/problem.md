# 08. Course Schedule

- **LeetCode:** [#207](https://leetcode.com/problems/course-schedule/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(V+E), Space O(V+E)

## Problem

There are a total of `numCourses` courses you have to take, labeled from `0` to `numCourses - 1`. You are given an array `prerequisites` where `prerequisites[i] = [a_i, b_i]` indicates that you **must** take course `b_i` first if you want to take course `a_i`.

Return `True` if you can finish all courses. Otherwise, return `False`.

## Constraints

- `1 <= numCourses <= 2000`
- `0 <= prerequisites.length <= 5000`
- `prerequisites[i].length == 2`
- `0 <= a_i, b_i < numCourses`
- All the pairs `prerequisites[i]` are **unique**.

## Examples

### Example 1
```
Input:  numCourses = 2, prerequisites = [[1,0]]
Output: True
```

### Example 2
```
Input:  numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: False
```

### Example 3
```
Input:  numCourses = 4, prerequisites = [[1,0],[2,1],[3,2]]
Output: True
```

## Hints

<details><summary>Hint 1 — graph framing</summary>
Build a directed graph: edge `b -> a` means "after b, you may take a". Finishing all courses is possible iff the graph has no cycle.
</details>

<details><summary>Hint 2 — algorithms</summary>
Either Kahn's algorithm (BFS with in-degree tracking — finish if you process all nodes) or DFS with a 3-color/visiting set to detect back-edges.
</details>
