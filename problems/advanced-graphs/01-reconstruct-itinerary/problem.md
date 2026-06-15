# 01. Reconstruct Itinerary

- **LeetCode:** [#332](https://leetcode.com/problems/reconstruct-itinerary/)
- **Difficulty:** Hard
- **Pattern:** Advanced Graphs
- **Target:** Time O(E log E), Space O(E)

## Problem

You are given a list of airline `tickets` where `tickets[i] = [from_i, to_i]` represents the departure and arrival airports of a flight. Reconstruct the itinerary in order and return it.

All of the tickets belong to a person who departs from `"JFK"`, so the itinerary must begin with `"JFK"`. If there are multiple valid itineraries, return the one with the smallest **lexical order** when read as a single concatenated string.

You must use all the tickets exactly once.

## Constraints

- `1 <= tickets.length <= 300`
- `tickets[i].length == 2`
- `from_i.length == 3` and `to_i.length == 3`
- `from_i` and `to_i` consist of uppercase English letters.
- `from_i != to_i`
- A valid itinerary is guaranteed to exist.

## Examples

### Example 1
```
Input:  tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
Output: ["JFK","MUC","LHR","SFO","SJC"]
```

### Example 2
```
Input:  tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]
Output: ["JFK","ATL","JFK","SFO","ATL","SFO"]
Explanation: ["JFK","SFO","ATL","JFK","ATL","SFO"] is also valid but smaller in lexical order is ["JFK","ATL",...]
```

### Example 3
```
Input:  tickets = [["JFK","KUL"],["JFK","NRT"],["NRT","JFK"]]
Output: ["JFK","NRT","JFK","KUL"]
```

## Hints

<details><summary>Hint 1 — graph model</summary>
Treat each airport as a node and each ticket as a directed edge. You're looking for an Eulerian path that uses every edge exactly once, starting at JFK.
</details>

<details><summary>Hint 2 — Hierholzer's algorithm</summary>
Sort each adjacency list (e.g., use a min-heap), then run DFS from JFK. When a node has no more outgoing edges, prepend it to the result. Reverse at the end.
</details>
