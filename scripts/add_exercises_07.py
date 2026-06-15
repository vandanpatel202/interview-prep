"""Add inline practice exercises to 07-heaps.ipynb.

Inserts a `## Try it yourself` section with three warmup exercises just before
the existing "Mental checklist" markdown cell. Idempotent.
"""
import json
from pathlib import Path

NB_PATH = Path("/home/devuser/interview-prep/fundamentals/07-heaps.ipynb")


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


# === Exercise content ===

SECTION_MD = """## Try it yourself

Three warmups to cement the size-k heap pattern and the "pop-two-push-one" idiom.
Stub each function with `pass`, then run the test cell — it prints a checkmark per
case and won't raise on a stub. Fill in the body when you're ready."""

EX1_MD = """### Exercise 1 — kth smallest element

Given an unsorted list `nums` and an integer `k`, return the kth smallest value
(1-indexed: `k=1` is the minimum). Use a size-k **max-heap** so the root is the
worst (largest) of the k smallest so far — kick it out when something smaller arrives.

**Target:** O(n log k) time, O(k) space."""

EX1_SKEL = """def kth_smallest(nums, k):
    \"\"\"Return the kth smallest element of nums (1-indexed).

    Time:  O(n log k)
    Space: O(k)
    \"\"\"
    # Your code here
    pass
"""

EX1_TEST = """cases = [
    (([5, 1, 8, 3, 2, 7], 3),         3),
    (([5, 1, 8, 3, 2, 7], 1),         1),
    (([5, 1, 8, 3, 2, 7], 6),         8),
    (([4, 4, 4, 4], 2),               4),
    (([-1, -5, 0, 2, 3], 2),         -1),
]
ok = stub = bad = 0
for inp, expected in cases:
    args = inp if isinstance(inp, tuple) else (inp,)
    try:
        got = kth_smallest(*args)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  kth_smallest{args} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  kth_smallest{args} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

EX2_MD = """### Exercise 2 — top-k frequent elements

Given a list `nums` and integer `k`, return the `k` most frequent values, in any
order. Count with a `Counter`, then keep a size-k **min-heap** keyed by frequency
so the lowest-frequency kept item is at the root, ready to be evicted.

**Target:** O(n log k) time, O(n) space."""

EX2_SKEL = """from collections import Counter
import heapq

def top_k_frequent(nums, k):
    \"\"\"Return the k most frequent elements of nums (order doesn't matter).

    Time:  O(n log k)
    Space: O(n)
    \"\"\"
    # Your code here
    pass
"""

EX2_TEST = """cases = [
    (([1, 1, 1, 2, 2, 3], 2),                 [1, 2]),
    (([1], 1),                                [1]),
    (([4, 4, 4, 5, 5, 6], 2),                 [4, 5]),
    (([7, 7, 8, 8, 9, 9, 10], 3),             [7, 8, 9]),
    (([-1, -1, -2, -2, -3], 2),               [-2, -1]),
]
ok = stub = bad = 0
for inp, expected in cases:
    args = inp if isinstance(inp, tuple) else (inp,)
    try:
        got = top_k_frequent(*args)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif sorted(got) == sorted(expected):
        print(f"  ✓  top_k_frequent{args} → {expected!r} (order-insensitive)"); ok += 1
    else:
        print(f"  ✗  top_k_frequent{args} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

EX3_MD = """### Exercise 3 — minimum cost to connect ropes

You have `ropes` of varying lengths. Joining two ropes of length `a` and `b`
costs `a + b` and produces a single rope of length `a + b`. Repeatedly join until
one rope remains; return the **total cost**. Classic priority-queue greedy:
always merge the two **shortest** ropes (`heappop` twice, push the sum back).

**Target:** O(n log n) time, O(n) space. Edge case: fewer than 2 ropes → cost 0."""

EX3_SKEL = """import heapq

def min_cost_connect_ropes(ropes):
    \"\"\"Minimum total cost to merge all ropes into one.

    Time:  O(n log n)
    Space: O(n)
    \"\"\"
    # Your code here
    pass
"""

EX3_TEST = """cases = [
    (([4, 3, 2, 6],),         29),
    (([1, 8, 3, 5],),         30),
    (([5],),                   0),
    (([],),                    0),
    (([1, 2, 3, 4, 5],),      33),
]
ok = stub = bad = 0
for inp, expected in cases:
    args = inp if isinstance(inp, tuple) else (inp,)
    try:
        got = min_cost_connect_ropes(*args)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None and expected != 0:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got is None and expected == 0:
        # Stub returns None even for the zero-cost cases; treat as stub.
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  min_cost_connect_ropes{args} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  min_cost_connect_ropes{args} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


def main():
    nb = json.loads(NB_PATH.read_text())

    # Find the "Mental checklist" cell by literal-string scan.
    checklist_idx = next(
        (i for i, c in enumerate(nb["cells"])
         if c.get("cell_type") == "markdown"
         and "Mental checklist" in "".join(c.get("source", []))),
        -1,
    )
    if checklist_idx < 0:
        raise SystemExit("could not find 'Mental checklist' cell")

    # Insert AFTER the cell before the checklist, i.e. before the checklist itself.
    target = checklist_idx - 1

    new_cells = [
        md_cell("exercises-07-section", SECTION_MD),
        md_cell("exercise-07-1-md", EX1_MD),
        code_cell("exercise-07-1-skel", EX1_SKEL),
        code_cell("exercise-07-1-test", EX1_TEST),
        md_cell("exercise-07-2-md", EX2_MD),
        code_cell("exercise-07-2-skel", EX2_SKEL),
        code_cell("exercise-07-2-test", EX2_TEST),
        md_cell("exercise-07-3-md", EX3_MD),
        code_cell("exercise-07-3-skel", EX3_SKEL),
        code_cell("exercise-07-3-test", EX3_TEST),
    ]

    insert_after(nb, target, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}: inserted {len(new_cells)} cells before idx {checklist_idx}")


if __name__ == "__main__":
    main()
