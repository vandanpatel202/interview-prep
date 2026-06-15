"""Add inline practice exercises to fundamentals/04-stacks-and-queues.ipynb.

Inserts a `## Try it yourself` section (2-3 exercises) just before the
existing "Mental checklist" markdown cell. Idempotent.
"""
import json
from pathlib import Path

NB_PATH = Path("/home/devuser/interview-prep/fundamentals/04-stacks-and-queues.ipynb")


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


def insert_before(nb: dict, predicate, new_cells: list) -> None:
    """Insert new_cells just before the first cell matching predicate. Idempotent on new-cell ids."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return  # already patched
    idx = next((i for i, c in enumerate(cells) if predicate(c)), -1)
    if idx < 0:
        raise ValueError("anchor cell not found")
    for j, nc in enumerate(new_cells):
        cells.insert(idx + j, nc)


# === Build the cells ===

SECTION_MD = """## Try it yourself

Three warmups that drill the core moves: stack-based processing, monotonic stack, and a FIFO queue with `deque`. Stub-friendly — leave the body as `pass` and the test cell will still run."""

# --- Exercise 1: Remove adjacent duplicates (stack-based string processing) ---

EX1_MD = """### 1. Remove adjacent duplicates

Given a string of lowercase letters, repeatedly remove any two adjacent equal characters until no such pair remains. Return the final string. Classic stack-as-you-go: push each char, but pop instead if it matches the top. **Target: O(n) time, O(n) space.**"""

EX1_SKEL = '''def remove_adjacent_duplicates(s: str) -> str:
    """Repeatedly remove adjacent equal characters. Return what's left.

    Target complexity: O(n) time, O(n) space.
    """
    # Your code here
    pass
'''

EX1_TEST = '''cases = [
    ("abbaca", "ca"),
    ("azxxzy", "ay"),
    ("aaaaaaaa", ""),
    ("", ""),
    ("abc", "abc"),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = remove_adjacent_duplicates(inp)
    except Exception as e:
        print(f"  ✗ {inp!r:12} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {inp!r:12} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {inp!r:12} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {inp!r:12} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''

# --- Exercise 2: Next greater element (monotonic stack, index-mapped) ---

EX2_MD = """### 2. Next greater element

Given an array `nums`, return an array where `out[i]` is the next element to the **right** of `nums[i]` that is strictly greater than `nums[i]`, or `-1` if none exists. Monotonic-decreasing stack of indices: pop while the current value beats the top. **Target: O(n) time, O(n) space.**"""

EX2_SKEL = '''def next_greater_element(nums: list[int]) -> list[int]:
    """For each index, find the next strictly-greater value to the right (or -1).

    Target complexity: O(n) time, O(n) space.
    """
    # Your code here
    pass
'''

EX2_TEST = '''cases = [
    ([2, 1, 3, 2, 5],   [3, 3, 5, 5, -1]),
    ([5, 4, 3, 2, 1],   [-1, -1, -1, -1, -1]),
    ([1, 2, 3, 4, 5],   [2, 3, 4, 5, -1]),
    ([2, 7, 3, 5, 4, 6], [7, -1, 5, 6, 6, -1]),
    ([],                []),
    ([42],              [-1]),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = next_greater_element(inp)
    except Exception as e:
        print(f"  ✗ {str(inp):24} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {str(inp):24} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {str(inp):24} → {expected}"); ok += 1
    else:
        print(f"  ✗  {str(inp):24} got {got}, expected {expected}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''

# --- Exercise 3: Moving average (deque as FIFO sliding window) ---

EX3_MD = """### 3. Moving average from a data stream

Implement `MovingAverage(size)` with `next(val) -> float` returning the average of the last `size` values (or fewer if not yet full). Pure FIFO sliding window — `deque(maxlen=size)` does the bookkeeping, and you keep a running sum to stay O(1) per call. **Target: O(1) per `next` call, O(size) space.**"""

EX3_SKEL = '''from collections import deque

class MovingAverage:
    """Sliding-window average over the last `size` values seen.

    Target: O(1) per next() call, O(size) space.
    """
    def __init__(self, size: int):
        # Your code here
        pass

    def next(self, val: float) -> float:
        # Your code here
        pass
'''

EX3_TEST = '''# Each case: (window_size, [calls], [expected_after_each_call])
cases = [
    (3, [1, 10, 3, 5],     [1.0, 5.5, 14/3, 6.0]),
    (1, [4, 7, 2],         [4.0, 7.0, 2.0]),
    (5, [1, 2, 3],         [1.0, 1.5, 2.0]),
    (2, [0, 0, 0, 0],      [0.0, 0.0, 0.0, 0.0]),
]
ok = stub = bad = 0
for size, calls, expected_seq in cases:
    label = f"size={size} {calls}"
    try:
        ma = MovingAverage(size)
        got_seq = [ma.next(v) for v in calls]
    except Exception as e:
        print(f"  ✗ {label:28} raised {type(e).__name__}: {e}"); bad += 1; continue
    if any(g is None for g in got_seq):
        print(f"  ·  {label:28} stub (returned None)"); stub += 1
    elif all(abs(g - e) < 1e-9 for g, e in zip(got_seq, expected_seq)):
        print(f"  ✓  {label:28} → {[round(x, 3) for x in expected_seq]}"); ok += 1
    else:
        print(f"  ✗  {label:28} got {got_seq}, expected {expected_seq}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


def main() -> None:
    nb = json.loads(NB_PATH.read_text())

    def is_mental_checklist(cell: dict) -> bool:
        if cell.get("cell_type") != "markdown":
            return False
        src = cell.get("source", "")
        if isinstance(src, list):
            src = "".join(src)
        return "Mental checklist" in src

    new_cells = [
        md_cell("exercise-04-section", SECTION_MD),
        md_cell("exercise-04-1-md", EX1_MD),
        code_cell("exercise-04-1-skel", EX1_SKEL),
        code_cell("exercise-04-1-test", EX1_TEST),
        md_cell("exercise-04-2-md", EX2_MD),
        code_cell("exercise-04-2-skel", EX2_SKEL),
        code_cell("exercise-04-2-test", EX2_TEST),
        md_cell("exercise-04-3-md", EX3_MD),
        code_cell("exercise-04-3-skel", EX3_SKEL),
        code_cell("exercise-04-3-test", EX3_TEST),
    ]

    insert_before(nb, is_mental_checklist, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}")


if __name__ == "__main__":
    main()
