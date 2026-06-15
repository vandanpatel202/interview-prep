"""Add inline 'Try it yourself' exercises to 01-complexity-and-big-o.ipynb.

Inserts 3 exercises (markdown + skeleton + test triplets) just before the
closing recap cell. The brief refers to a 'Mental checklist' cell; this
notebook's equivalent closing cell is 'What to say in an interview', so we
match on either literal. Idempotent on exercise cell ids.
"""
import json
from pathlib import Path

NB_PATH = Path("/home/devuser/interview-prep/fundamentals/01-complexity-and-big-o.ipynb")

ANCHORS = ("Mental checklist", "What to say in an interview")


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


def find_anchor_index(cells: list) -> int:
    for i, c in enumerate(cells):
        src = "".join(c.get("source", []))
        if any(a in src for a in ANCHORS):
            return i
    raise ValueError(f"could not find any of {ANCHORS!r} in notebook")


def insert_before(nb: dict, anchor_idx: int, new_cells: list) -> int:
    """Insert new_cells immediately before anchor_idx. Idempotent on cell ids."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return -1  # already patched
    for j, nc in enumerate(new_cells):
        cells.insert(anchor_idx + j, nc)
    return anchor_idx


# === Exercise 1: write a function with O(n) target complexity ===

EX1_MD = """## Try it yourself

Three short drills. The first two ask you to *implement* a function at a target complexity; the third asks you to *identify* the complexity of code you're given. Run the test cell to grade your stub.

### Exercise 1 — Two-sum (target: O(n) time, O(n) space)

Given a list of integers `nums` and an integer `target`, return a tuple `(i, j)` of indices (with `i < j`) such that `nums[i] + nums[j] == target`, or `None` if no such pair exists. The naive nested-loop solution is O(n²); use a hash map to hit **O(n) time, O(n) extra space** with a single pass."""

EX1_SKEL = '''def two_sum_target(nums, target):
    """Return (i, j) with i < j and nums[i] + nums[j] == target, else None.

    Target complexity: O(n) time, O(n) space.
    """
    # Your code here
    pass
'''

EX1_TEST = '''cases = [
    (([2, 7, 11, 15], 9), (0, 1)),
    (([3, 2, 4], 6), (1, 2)),
    (([3, 3], 6), (0, 1)),
    (([1, 2, 3, 4], 8), None),
    (([], 0), None),
]
ok = stub = bad = 0
for (nums, target), expected in cases:
    label = f"({nums}, {target})"
    try:
        got = two_sum_target(nums, target)
    except Exception as e:
        print(f"  ✗  {label:25} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {label:25} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {label:25} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {label:25} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


# === Exercise 2: write a function with O(log n) target complexity ===

EX2_MD = """### Exercise 2 — First index ≥ target (target: O(log n) time, O(1) space)

Given a **sorted** ascending list `arr` and a value `target`, return the smallest index `i` such that `arr[i] >= target`, or `len(arr)` if no such index exists (i.e. target is larger than every element). A linear scan is O(n); use binary search to hit **O(log n) time, O(1) space**."""

EX2_SKEL = '''def first_at_least(arr, target):
    """Smallest index i with arr[i] >= target, else len(arr).

    Target complexity: O(log n) time, O(1) space. Assumes arr is sorted ascending.
    """
    # Your code here
    pass
'''

EX2_TEST = '''cases = [
    (([1, 3, 5, 7, 9], 5), 2),
    (([1, 3, 5, 7, 9], 6), 3),
    (([1, 3, 5, 7, 9], 0), 0),
    (([1, 3, 5, 7, 9], 10), 5),
    (([], 3), 0),
    (([2, 2, 2, 2], 2), 0),
]
ok = stub = bad = 0
for (arr, target), expected in cases:
    label = f"({arr}, {target})"
    try:
        got = first_at_least(arr, target)
    except Exception as e:
        print(f"  ✗  {label:30} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {label:30} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {label:30} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {label:30} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


# === Exercise 3: identify complexity of given code ===

EX3_MD = """### Exercise 3 — Name that complexity

Below are four short functions. For each, return a string from `{"O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)"}` describing its time complexity in terms of `n = len(arr)` (or just `n` for the integer-argument cases). Implement `classify(label)` to return the right Big-O string for each `label`. Look at the functions in the docstring, reason from the rules in this notebook, and return your answer.

```python
# A: def f(arr): return arr[-1] if arr else None
# B: def f(arr):
#        s = 0
#        for x in arr: s += x
#        return s
# C: def f(arr):
#        for i in range(len(arr)):
#            for j in range(i+1, len(arr)):
#                if arr[i] == arr[j]: return True
#        return False
# D: def f(n):
#        if n <= 1: return n
#        return f(n-1) + f(n-2)   # naive Fibonacci
```"""

EX3_SKEL = '''def classify(label):
    """Return the Big-O time complexity of function `label` ('A', 'B', 'C', or 'D').

    See the markdown cell above for the four function bodies. Output one of:
    "O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)".
    """
    # Your code here
    pass
'''

EX3_TEST = '''cases = [
    ("A", "O(1)"),
    ("B", "O(n)"),
    ("C", "O(n^2)"),
    ("D", "O(2^n)"),
]
ok = stub = bad = 0
for label, expected in cases:
    try:
        got = classify(label)
    except Exception as e:
        print(f"  ✗  {label!r:6} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {label!r:6} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {label!r:6} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {label!r:6} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


NEW_CELLS = [
    md_cell("exercise-01-md", EX1_MD),
    code_cell("exercise-01-skel", EX1_SKEL),
    code_cell("exercise-01-test", EX1_TEST),
    md_cell("exercise-02-md", EX2_MD),
    code_cell("exercise-02-skel", EX2_SKEL),
    code_cell("exercise-02-test", EX2_TEST),
    md_cell("exercise-03-md", EX3_MD),
    code_cell("exercise-03-skel", EX3_SKEL),
    code_cell("exercise-03-test", EX3_TEST),
]


def main() -> None:
    nb = json.loads(NB_PATH.read_text())
    anchor_idx = find_anchor_index(nb["cells"])
    inserted_at = insert_before(nb, anchor_idx, NEW_CELLS)
    if inserted_at < 0:
        print(f"already patched — exercise cells present in {NB_PATH.name}")
        return
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"inserted {len(NEW_CELLS)} cells at index {inserted_at} of {NB_PATH.name}")


if __name__ == "__main__":
    main()
