# 05. Task Scheduler

- **LeetCode:** [#621](https://leetcode.com/problems/task-scheduler/)
- **Difficulty:** Medium
- **Pattern:** Heap / Priority Queue
- **Target:** Time O(n) (counting) or O(n log 26), Space O(1) — fixed alphabet

## Problem

Given a character array `tasks`, representing the tasks a CPU needs to do, where each letter represents a different task, the CPU could complete each task in **one unit of time**. For each unit of time, the CPU could complete either one task or just be idle.

However, there is a non-negative integer `n` that represents the **cooldown** period between two same tasks (the same letter in the array), that is that there must be at least `n` units of time between any two same tasks.

Return the **least number of units of time** that the CPU will take to finish all the given tasks.

## Constraints

- `1 <= tasks.length <= 10^4`
- `tasks[i]` is an upper-case English letter.
- `0 <= n <= 100`

## Examples

### Example 1
```
Input:  tasks = ["A","A","A","B","B","B"], n = 2
Output: 8
Explanation: A -> B -> idle -> A -> B -> idle -> A -> B
```

### Example 2
```
Input:  tasks = ["A","C","A","B","D","B"], n = 1
Output: 6
Explanation: No idle time needed.
```

### Example 3
```
Input:  tasks = ["A","A","A","B","B","B"], n = 0
Output: 6
```

## Hints

<details><summary>Hint 1 — greedy with heap</summary>
At each tick, run the task with the highest remaining count. A max-heap of counts plus a queue of `(ready_time, count)` for cooling tasks simulates this directly.
</details>

<details><summary>Hint 2 — math shortcut</summary>
Let `max_count` be the highest frequency and `t` be how many tasks share that frequency. The answer is `max((max_count - 1) * (n + 1) + t, len(tasks))`.
</details>
