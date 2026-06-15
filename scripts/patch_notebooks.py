"""One-shot patch script for the 3 fundamentals notebooks flagged by review.

- 03-linked-lists: add doubly-linked example (after cell-2) + cycle-start follow-up (after cell-11)
- 07-heaps: add MedianFinder two-heap worked example (after cell-18)
- 08-graphs: add Kahn's topo sort (after cell-17) + Dijkstra (after cell-20)
"""
import json
from pathlib import Path

ROOT = Path("/home/devuser/interview-prep/fundamentals")


def md_cell(cell_id: str, source: str) -> dict:
    return {
        "cell_type": "markdown",
        "id": cell_id,
        "metadata": {},
        "source": source.splitlines(keepends=True),
    }


def code_cell(cell_id: str, source: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "id": cell_id,
        "metadata": {},
        "outputs": [],
        "source": source.splitlines(keepends=True),
    }


def insert_after(nb: dict, target, new_cells: list) -> None:
    """Insert after a cell, identified by str id OR int index. Idempotent on new-cell ids."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return  # already patched
    if isinstance(target, int):
        idx = target
    else:
        idx = next((i for i, c in enumerate(cells) if c.get("id") == target), -1)
        if idx < 0:
            raise ValueError(f"cell id {target!r} not found")
    for j, nc in enumerate(new_cells):
        cells.insert(idx + 1 + j, nc)


def patch(path: Path, edits: list) -> None:
    # Apply edits highest-index-first so earlier indices remain stable as we insert.
    nb = json.loads(path.read_text())
    sortable = sorted(
        enumerate(edits),
        key=lambda kv: kv[1][0] if isinstance(kv[1][0], int) else -1,
        reverse=True,
    )
    for _, (target, new_cells) in sortable:
        insert_after(nb, target, new_cells)
    path.write_text(json.dumps(nb, indent=1) + "\n")


# === 03 linked-lists ===

DLL_MD = """### A tiny doubly-linked sketch

To make the table above concrete, here's a minimal doubly-linked node and an O(1) arbitrary-position delete — the same trick LRU caches use to evict an item from the middle of the access order in constant time. The key move is that, given a node, you already have both `prev` and `next`, so you can splice it out without rescanning the list."""

DLL_CODE = """class DListNode:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def link(a, b):
    a.next = b
    b.prev = a

def delete(node):
    \"\"\"O(1) arbitrary delete — we already hold prev and next via the node itself.\"\"\"
    if node.prev: node.prev.next = node.next
    if node.next: node.next.prev = node.prev
    node.prev = node.next = None   # detach (helps GC, prevents stale traversal)

# Build a <-> b <-> c <-> d, then delete c in O(1)
a, b, c, d = DListNode("a"), DListNode("b"), DListNode("c"), DListNode("d")
link(a, b); link(b, c); link(c, d)

delete(c)

node, vals = a, []
while node is not None:
    vals.append(node.val); node = node.next
print(vals)   # ['a', 'b', 'd']
"""

CYCLE_START_MD = """### Follow-up: find the *start* of the cycle (Floyd's phase 2)

Once you know there's a cycle, the standard follow-up is *where does the cycle begin?* The trick: when tortoise and hare meet, restart one pointer at `head` and walk both **one step at a time** — they meet again exactly at the cycle entry.

**Why it works.** Let `L` = distance from head to cycle entry, `C` = cycle length. When slow and fast first meet, slow has walked `L + k` steps for some `k`, and the gap between them (`L + k`) is a multiple of `C`. Walking another `L` steps from head, and `L` more from the meeting point, both land at the entry."""

CYCLE_START_CODE = """def cycle_start(head):
    \"\"\"Return the node where the cycle begins, or None if there is no cycle.\"\"\"
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:                 # phase 1: they meet inside the cycle
            slow = head                  # phase 2: restart slow at head
            while slow is not fast:      # walk one step at a time
                slow = slow.next
                fast = fast.next
            return slow                  # meeting point = cycle entry
    return None

# 1 -> 2 -> 3 -> 4 -> 5 -> back to 3
head = from_list([1, 2, 3, 4, 5])
tail = head
while tail.next is not None:
    tail = tail.next
tail.next = head.next.next               # connect 5 -> 3 (cycle entry)

print(cycle_start(head).val)             # 3
print(cycle_start(from_list([1, 2, 3]))) # None
"""

patch(ROOT / "03-linked-lists.ipynb", [
    ("cell-2", [md_cell("cell-2-dll-md", DLL_MD), code_cell("cell-2-dll-code", DLL_CODE)]),
    ("cell-11", [md_cell("cell-11-cyclestart-md", CYCLE_START_MD), code_cell("cell-11-cyclestart-code", CYCLE_START_CODE)]),
])


# === 07 heaps ===

MEDIAN_MD = """## Worked example: median of a data stream

`MedianFinder` shows up constantly (LC #295). Stream of numbers; support `addNum(x)` and `findMedian()`. The two-heap pattern gives O(log n) per insert and O(1) per query:

- `lo` is a **max-heap** holding the smaller half (negate to simulate, since `heapq` is min-only).
- `hi` is a **min-heap** holding the larger half.

Keep the sizes within 1 of each other. The median is either the top of the larger heap (odd count) or the average of both tops (even count)."""

MEDIAN_CODE = """import heapq

class MedianFinder:
    def __init__(self):
        self.lo = []   # max-heap (negated) — smaller half
        self.hi = []   # min-heap            — larger half

    def addNum(self, x: int) -> None:
        # Funnel x through lo so the largest of the smaller half can bubble up to hi.
        heapq.heappush(self.lo, -x)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        # Rebalance: lo holds the extra element on odd count.
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return -self.lo[0]                       # odd count
        return (-self.lo[0] + self.hi[0]) / 2        # even count

mf = MedianFinder()
for x in [1, 2, 3, 4, 5]:
    mf.addNum(x)
    print(f"after {x}: median = {mf.findMedian()}")
# after 1: median = 1
# after 2: median = 1.5
# after 3: median = 2
# after 4: median = 2.5
# after 5: median = 3
"""

patch(ROOT / "07-heaps.ipynb", [
    (18, [md_cell("cell-18-median-md", MEDIAN_MD), code_cell("cell-18-median-code", MEDIAN_CODE)]),
])


# === 08 graphs ===

KAHN_MD = """## Topological sort — Kahn's algorithm

For a **DAG**, a topological order is any vertex ordering where every edge `u -> v` appears with `u` before `v`. **Kahn's** is the BFS-flavored version: repeatedly pick a node with in-degree 0, append it, decrement the in-degree of its successors. If you can't process all `V` nodes, there's a cycle.

This is the algorithm hiding behind half the dependency-resolution interview problems (Course Schedule, Alien Dictionary, build orders). Same complexity as DFS-based topo sort: **O(V + E)**."""

KAHN_CODE = """from collections import deque

def topo_sort_kahn(graph, nodes):
    \"\"\"Return a topological order, or [] if the graph has a cycle.\"\"\"
    in_degree = {n: 0 for n in nodes}
    for u in nodes:
        for v in graph[u]:
            in_degree[v] = in_degree.get(v, 0) + 1

    queue = deque(n for n in nodes if in_degree[n] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)
    return order if len(order) == len(nodes) else []   # short = cycle

# 5 -> 0,  4 -> 0,  4 -> 1,  2 -> 3,  3 -> 1
dag = build_directed([(5, 0), (4, 0), (4, 1), (2, 3), (3, 1)])
print(topo_sort_kahn(dag, [0, 1, 2, 3, 4, 5]))    # a valid order, e.g. [2, 4, 5, 3, 0, 1]

cyclic = build_directed([(0, 1), (1, 2), (2, 0)])
print(topo_sort_kahn(cyclic, [0, 1, 2]))          # [] — cycle detected
"""

DIJKSTRA_MD = """## Dijkstra — shortest paths in a weighted graph (non-negative edges)

When edge weights aren't all 1, BFS lies. **Dijkstra** uses a min-heap to always expand the next-closest node — same idea as BFS, just ordered by accumulated distance instead of hop count. The hard requirement: **non-negative weights only.** Negative edges can re-open settled nodes; for those, reach for Bellman-Ford (or Johnson's for all-pairs).

**Complexity** with a binary heap: **O((V + E) log V)** time, **O(V)** space. The lazy-delete pattern below (`if d > dist[u]: continue`) is the standard `heapq`-friendly substitute for true decrease-key."""

DIJKSTRA_CODE = """import heapq

def dijkstra(graph, start):
    \"\"\"Shortest distance from `start` to every reachable node.

    `graph[u]` yields `(neighbor, weight)`. Returns {node: distance}.
    \"\"\"
    dist = {start: 0}
    heap = [(0, start)]                          # (distance_so_far, node)
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:                          # stale entry — already settled u via a shorter path
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(heap, (nd, v))    # old entries linger; the guard above skips them
    return dist

# Weighted undirected: A-B 1, A-C 4, B-C 2, B-D 5, C-D 1
weighted = defaultdict(list)
for u, v, w in [("A","B",1), ("A","C",4), ("B","C",2), ("B","D",5), ("C","D",1)]:
    weighted[u].append((v, w))
    weighted[v].append((u, w))

print(dijkstra(weighted, "A"))   # {'A': 0, 'B': 1, 'C': 3, 'D': 4}
"""

patch(ROOT / "08-graphs.ipynb", [
    (17, [md_cell("cell-17-kahn-md", KAHN_MD), code_cell("cell-17-kahn-code", KAHN_CODE)]),
    (20, [md_cell("cell-20-dijkstra-md", DIJKSTRA_MD), code_cell("cell-20-dijkstra-code", DIJKSTRA_CODE)]),
])

print("patched all three notebooks")
