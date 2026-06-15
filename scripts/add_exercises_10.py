"""Add a `## Try it yourself` section with 2-3 practice exercises to
10-sorting.ipynb, inserted just before the "Mental checklist" markdown cell.

This notebook has cells with `id: None`, so we locate the "Mental checklist"
cell by scanning sources and use INDEX-based insertion.

Each exercise is three cells: a markdown prompt, a skeleton code cell with
docstring + `pass`, and a test cell that prints check/stub/fail markers
without raising when the function returns None.

Idempotent: re-running detects the exercises section by its id and bails.
"""
import json
from pathlib import Path

ROOT = Path("/home/devuser/interview-prep/fundamentals")
NB_PATH = ROOT / "10-sorting.ipynb"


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
        return
    if isinstance(target, int):
        idx = target
    else:
        idx = next((i for i, c in enumerate(cells) if c.get("id") == target), -1)
        if idx < 0:
            raise ValueError(f"cell id {target!r} not found")
    for j, nc in enumerate(new_cells):
        cells.insert(idx + 1 + j, nc)


def find_mental_checklist_index(nb: dict) -> int:
    for i, c in enumerate(nb["cells"]):
        if c.get("cell_type") != "markdown":
            continue
        src = "".join(c.get("source", []))
        if "Mental checklist" in src:
            return i
    raise ValueError("could not find 'Mental checklist' cell")


# === section header ===

SECTION_MD = """## Try it yourself

Three warmups for the reflexes that actually show up: building a `key=` for a multi-key sort, running quickselect to grab the k-th smallest without sorting the whole list, and partitioning in place by a predicate (the move at the heart of quicksort and Dutch-flag).

Each test cell prints check / stub / fail per case and a summary at the end. Stubs (`pass`) print as `stub` until you fill the body in."""

SECTION_CELL = md_cell("exercise-10-section-md", SECTION_MD)


# === exercise 1: sort_by_custom_key ===

EX1_MD = """### Exercise 1 — sort by a compound key

Given a list of `(name, age, score)` tuples, return a new list sorted by `score` **descending**, ties broken by `age` **ascending**, ties broken by `name` **ascending**. The hands-on point: a tuple `key=` with one negated field is usually cleaner than chained stable passes.

**Complexity:** O(n log n) time (Timsort), O(n) space for the new list."""

EX1_CODE = '''def sort_by_score(records):
    """Return records sorted by score desc, then age asc, then name asc.

    `records` is a list of (name: str, age: int, score: int) tuples.

    Time: O(n log n)   Space: O(n).
    """
    # Your code here
    pass
'''

EX1_TEST = '''cases = [
    (
        [("alice", 30, 90), ("bob", 25, 90), ("carol", 30, 80)],
        [("bob", 25, 90), ("alice", 30, 90), ("carol", 30, 80)],
    ),
    (
        [],
        [],
    ),
    (
        [("a", 20, 50)],
        [("a", 20, 50)],
    ),
    (
        # all-equal scores: age tiebreak, then name tiebreak
        [("zoe", 40, 75), ("amy", 40, 75), ("bob", 30, 75)],
        [("bob", 30, 75), ("amy", 40, 75), ("zoe", 40, 75)],
    ),
]
ok = stub = bad = 0
for inp, expected in cases:
    args = (inp,)
    try:
        got = sort_by_score(*args)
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


# === exercise 2: quickselect_smallest ===

EX2_MD = """### Exercise 2 — quickselect for the k-th smallest

Return the **k-th smallest** value (1-indexed: `k=1` is the minimum, `k=len(arr)` is the maximum). Use the partition-based quickselect pattern from the building-blocks section — recurse into only the side containing rank `k`. Don't sort the whole array.

**Complexity:** average O(n) time, worst O(n²) without random pivot; O(n) extra space if you copy the input."""

EX2_CODE = '''def kth_smallest(arr, k):
    """Return the k-th smallest element (1-indexed).

    Assume 1 <= k <= len(arr). Don't mutate the caller's list.

    Time: average O(n)   Space: O(n) for the copy.
    """
    # Your code here
    pass
'''

EX2_TEST = '''cases = [
    (([3, 1, 5, 2, 4], 3), 3),
    (([1], 1), 1),
    (([7, 7, 7], 2), 7),
    (([5, 4, 3, 2, 1], 1), 1),
    (([5, 4, 3, 2, 1], 5), 5),
    (([9, -2, 4, 0, 11, -5], 2), -2),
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
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


# === exercise 3: partition by predicate ===

EX3_MD = """### Exercise 3 — partition in place by a predicate

Reorder `arr` **in place** so every element where `pred(x)` is truthy comes before every element where it's falsy. Return the index of the first falsy element (i.e., the count of truthy ones). Relative order within each side does **not** need to be preserved — this is the Lomuto/Dutch-flag style move that lives inside quicksort.

**Complexity:** O(n) time with two pointers, O(1) extra space."""

EX3_CODE = '''def partition_by(arr, pred):
    """In-place partition: truthy(pred) first, falsy after. Return split index.

    The split index equals the number of truthy elements. Relative order
    within each side is not guaranteed.

    Time: O(n)   Space: O(1).
    """
    # Your code here
    pass
'''

EX3_TEST = '''def _check(arr, pred, split):
    # split must be the count of truthy items; left side all truthy, right side all falsy.
    if not isinstance(split, int): return False
    if split < 0 or split > len(arr): return False
    if sum(1 for x in arr if pred(x)) != split: return False
    if any(not pred(x) for x in arr[:split]): return False
    if any(pred(x) for x in arr[split:]): return False
    return True

cases = [
    # (input list, predicate, expected split index)
    ([1, 2, 3, 4, 5, 6], lambda x: x % 2 == 0, 3),     # 3 evens
    ([], lambda x: True, 0),
    ([1, 1, 1], lambda x: x > 0, 3),                    # all truthy
    ([0, 0, 0], lambda x: x > 0, 0),                    # all falsy
    ([5, -1, 4, -2, 3, -3], lambda x: x > 0, 3),
    ([2, 4, 1, 3, 6, 5], lambda x: x < 4, 3),
]
ok = stub = bad = 0
for arr, pred, expected_split in cases:
    work = list(arr)
    try:
        got = partition_by(work, pred)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and len(arr) > 0:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected_split and _check(work, pred, got):
        print(f"  ✓  split={got}, arr={work}"); ok += 1
    else:
        print(f"  ✗  got split={got!r}, arr={work}, expected split={expected_split}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


def main() -> None:
    nb = json.loads(NB_PATH.read_text())
    mc_idx = find_mental_checklist_index(nb)
    # Insert immediately before "Mental checklist" — i.e., after the previous cell.
    target_idx = mc_idx - 1

    new_cells = [
        SECTION_CELL,
        md_cell("exercise-10-1-md", EX1_MD),
        code_cell("exercise-10-1-code", EX1_CODE),
        code_cell("exercise-10-1-test", EX1_TEST),
        md_cell("exercise-10-2-md", EX2_MD),
        code_cell("exercise-10-2-code", EX2_CODE),
        code_cell("exercise-10-2-test", EX2_TEST),
        md_cell("exercise-10-3-md", EX3_MD),
        code_cell("exercise-10-3-code", EX3_CODE),
        code_cell("exercise-10-3-test", EX3_TEST),
    ]

    insert_after(nb, target_idx, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}: inserted {len(new_cells)} cells before 'Mental checklist'")


if __name__ == "__main__":
    main()
