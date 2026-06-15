"""Add inline practice exercises to 08-graphs.ipynb.

Inserts a `## Try it yourself` section with 3 fundamental warmup exercises
just before the existing "Mental checklist" markdown cell.

Idempotent: re-runs are no-ops once the section is in place.
"""
import json
from pathlib import Path

ROOT = Path("/home/devuser/interview-prep/fundamentals")
NB_PATH = ROOT / "08-graphs.ipynb"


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


def find_index_by_source(nb: dict, needle: str) -> int:
    for i, c in enumerate(nb["cells"]):
        if needle in "".join(c.get("source", [])):
            return i
    raise ValueError(f"no cell contains {needle!r}")


def insert_before(nb: dict, idx: int, new_cells: list) -> None:
    """Insert new_cells before index `idx`. Idempotent on new-cell ids."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells if c.get("id")}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return  # already patched
    for j, nc in enumerate(new_cells):
        cells.insert(idx + j, nc)


# ---------------------------------------------------------------------------
# Section header
# ---------------------------------------------------------------------------

SECTION_MD = """## Try it yourself

Three warmups that exercise the reflexes from this notebook — pick a representation, pick BFS or DFS, remember the visited set. Stubs return `None`; the test cells print a stub marker until you fill them in. Reuse `build_undirected`, `build_directed`, and `DIRS` from earlier cells."""

# ---------------------------------------------------------------------------
# Exercise 1: count connected components
# ---------------------------------------------------------------------------

EX1_MD = """### Exercise 1 — Count connected components

Given an undirected graph (adjacency list) and the list of all node labels, return the number of connected components. Each outer-loop start that isn't already visited fires one traversal and counts as one component.

**Target:** O(V + E) time, O(V) space."""

EX1_SKELETON = '''def num_components(graph, nodes):
    """Count connected components in an undirected graph.

    Complexity: O(V + E) time, O(V) space.
    """
    # Your code here
    pass
'''

EX1_TEST = '''g1 = build_undirected([(1, 2), (2, 3), (4, 5)])              # {1,2,3} and {4,5}
g2 = build_undirected([(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)])  # one big component
g3 = build_undirected([])                                     # isolated nodes only

cases = [
    ((g1, [1, 2, 3, 4, 5]), 2),
    ((g2, [1, 2, 3, 4, 5]), 1),
    ((g3, [7, 8, 9]),       3),
    ((build_undirected([(0, 1), (2, 3), (4, 5), (6, 7)]), [0, 1, 2, 3, 4, 5, 6, 7]), 4),
]

ok = stub = bad = 0
for inp, expected in cases:
    args = inp if isinstance(inp, tuple) else (inp,)
    try:
        got = num_components(*args)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''

# ---------------------------------------------------------------------------
# Exercise 2: BFS shortest hops
# ---------------------------------------------------------------------------

EX2_MD = """### Exercise 2 — Shortest hops (BFS)

Given an unweighted graph, return the minimum number of edges between `start` and `target`, or `-1` if unreachable. Same node returns `0`. This is the canonical BFS — `deque`, visited marked at push, first hit wins.

**Target:** O(V + E) time, O(V) space."""

EX2_SKELETON = '''def shortest_hops(graph, start, target):
    """Minimum edges from start to target, or -1 if unreachable.

    Complexity: O(V + E) time, O(V) space.
    """
    # Your code here
    pass
'''

EX2_TEST = '''#   1 - 2
#   |   |
#   3 - 4 - 5
gA = build_undirected([(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)])
# Disconnected: 1-2  and  10-11
gB = build_undirected([(1, 2), (10, 11)])

cases = [
    ((gA, 1, 1),   0),    # same node
    ((gA, 1, 5),   3),    # 1 -> 2 -> 4 -> 5  (or 1 -> 3 -> 4 -> 5)
    ((gA, 1, 4),   2),
    ((gA, 2, 3),   2),
    ((gB, 1, 11), -1),    # unreachable
]

ok = stub = bad = 0
for inp, expected in cases:
    args = inp if isinstance(inp, tuple) else (inp,)
    try:
        got = shortest_hops(*args)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''

# ---------------------------------------------------------------------------
# Exercise 3: grid flood-fill
# ---------------------------------------------------------------------------

EX3_MD = """### Exercise 3 — Grid flood-fill

Classic paint-bucket. Given a 2D grid, a starting cell `(sr, sc)`, and a `new_color`, replace the color of every cell 4-directionally connected to the start (sharing the start's original color) with `new_color`. Return the modified grid. If the start already has `new_color`, return the grid unchanged.

**Target:** O(R * C) time, O(R * C) space."""

EX3_SKELETON = '''def flood_fill(grid, sr, sc, new_color):
    """Paint-bucket fill from (sr, sc) with new_color.

    Complexity: O(R * C) time, O(R * C) space.
    """
    # Your code here
    pass
'''

EX3_TEST = '''def _copy(g):
    return [row[:] for row in g]

g1 = [
    [1, 1, 0],
    [1, 0, 0],
    [0, 0, 1],
]
expected1 = [
    [2, 2, 0],
    [2, 0, 0],
    [0, 0, 1],
]

g2 = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0],
]
expected2 = [
    [5, 5, 5],
    [5, 1, 5],
    [5, 5, 5],
]

# Noop: starting cell already has the new color.
g3 = [[7, 7], [7, 7]]
expected3 = [[7, 7], [7, 7]]

cases = [
    ((_copy(g1), 0, 0, 2), expected1),
    ((_copy(g2), 0, 0, 5), expected2),
    ((_copy(g3), 0, 0, 7), expected3),
]

ok = stub = bad = 0
for inp, expected in cases:
    args = inp if isinstance(inp, tuple) else (inp,)
    try:
        got = flood_fill(*args)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  → ok"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''

# ---------------------------------------------------------------------------
# Apply
# ---------------------------------------------------------------------------

def main() -> None:
    nb = json.loads(NB_PATH.read_text())
    checklist_idx = find_index_by_source(nb, "## Mental checklist before coding a graph problem")

    new_cells = [
        md_cell("cell-tryit-08-header", SECTION_MD),
        md_cell("cell-tryit-08-ex1-md", EX1_MD),
        code_cell("cell-tryit-08-ex1-skel", EX1_SKELETON),
        code_cell("cell-tryit-08-ex1-test", EX1_TEST),
        md_cell("cell-tryit-08-ex2-md", EX2_MD),
        code_cell("cell-tryit-08-ex2-skel", EX2_SKELETON),
        code_cell("cell-tryit-08-ex2-test", EX2_TEST),
        md_cell("cell-tryit-08-ex3-md", EX3_MD),
        code_cell("cell-tryit-08-ex3-skel", EX3_SKELETON),
        code_cell("cell-tryit-08-ex3-test", EX3_TEST),
    ]
    insert_before(nb, checklist_idx, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}")


if __name__ == "__main__":
    main()
