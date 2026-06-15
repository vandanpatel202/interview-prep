# 06. Time Based Key-Value Store

- **LeetCode:** [#981](https://leetcode.com/problems/time-based-key-value-store/)
- **Difficulty:** Medium
- **Pattern:** Binary Search
- **Target:** `set` O(1), `get` O(log n) per key, Space O(n)

## Problem

Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the `TimeMap` class:

- `TimeMap()` Initializes the object of the data structure.
- `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.
- `String get(String key, int timestamp)` Returns a value such that `set` was called previously, with `timestamp_prev <= timestamp`. If there are multiple such values, it returns the value associated with the **largest** `timestamp_prev`. If there are no values, it returns `""`.

## Constraints

- `1 <= key.length, value.length <= 100`
- `key` and `value` consist of lowercase English letters and digits.
- `1 <= timestamp <= 10^7`
- All the timestamps `timestamp` of `set` are **strictly increasing**.
- At most `2 * 10^5` calls will be made to `set` and `get`.

## Examples

### Example 1
```
Input:
["TimeMap","set","get","get","set","get","get"]
[[],["foo","bar",1],["foo",1],["foo",3],["foo","bar2",4],["foo",4],["foo",5]]

Output: [null,null,"bar","bar",null,"bar2","bar2"]
```

### Example 2
```
Input:
TimeMap tm; tm.set("a","x",5); tm.get("a", 4);
Output: ""   # no timestamp <= 4
```

### Example 3
```
Input:
TimeMap tm; tm.set("k","v1",1); tm.set("k","v2",10); tm.get("k", 5);
Output: "v1"   # largest timestamp <= 5 is 1
```

## Hints

<details><summary>Hint 1 — per-key sorted timestamps</summary>
Since `set` timestamps are strictly increasing per call order, store per key a list of `(timestamp, value)` pairs that's already sorted by timestamp.
</details>

<details><summary>Hint 2 — binary search the answer</summary>
On `get`, binary search the per-key list for the largest timestamp `<= queried timestamp`. `bisect_right` then step back one index works.
</details>
