# 08. Detect Squares

- **LeetCode:** [#2013](https://leetcode.com/problems/detect-squares/)
- **Difficulty:** Medium
- **Pattern:** Math & Geometry
- **Target:** `add` O(1), `count` O(n) over stored points

## Problem

You are given a stream of points on the **X-Y plane**. Design an algorithm that:

- **Adds** new points from the stream into a data structure. Duplicate points are allowed and should be treated as different points.
- Given a query point, **counts the number of ways** to choose three points from the data structure such that the three points and the query point form an **axis-aligned square** with **positive area**.

Implement the `DetectSquares` class:

- `DetectSquares()` Initializes the object with an empty data structure.
- `void add(int[] point)` Adds a new point `point = [x, y]` to the data structure.
- `int count(int[] point)` Counts the number of ways to form axis-aligned squares with point `point = [x, y]` as described above.

## Constraints

- `point.length == 2`
- `0 <= x, y <= 1000`
- At most `3000` calls **in total** will be made to `add` and `count`.

## Examples

### Example 1
```
Input:
["DetectSquares", "add", "add", "add", "count", "count", "add", "count"]
[[], [[3,10]], [[11,2]], [[3,2]], [[11,10]], [[14,8]], [[11,2]], [[11,10]]]

Output:
[null, null, null, null, 1, 0, null, 2]
```

### Example 2
```
add (1,1); add (2,2); add (1,2); add (2,1)
count (1,1)  -> 1   (square with corners (1,1),(2,2),(1,2),(2,1))
```

### Example 3
```
add (0,0); add (0,2); add (2,0)
count (2,2)  -> 1
```

## Hints

<details><summary>Hint 1 — iterate diagonals</summary>
Given query point `(qx, qy)`, iterate over every stored point `(x, y)` that could be the diagonally opposite corner: `|x - qx| == |y - qy|` and `x != qx`.
</details>

<details><summary>Hint 2 — multiply counts</summary>
For a valid diagonal, the other two corners are `(qx, y)` and `(x, qy)`. Multiply the counts of those three points stored in a `(x, y) -> count` dict.
</details>
