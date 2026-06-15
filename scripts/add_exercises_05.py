"""Add inline 'Try it yourself' practice exercises to 05-hash-tables.ipynb.

Inserts three exercises (each: markdown + skeleton + test) right BEFORE the
existing 'Mental checklist' markdown cell. Idempotent: re-running is a no-op
once the exercise cells exist (matched by their ids).

Picks:
  1. count_pairs_with_sum — complement lookup with frequency twist
  2. most_frequent       — frequency counting + arg-max
  3. group_by_length     — group-by-key with defaultdict(list)

None of these duplicate problems/arrays-and-hashing/.
"""
import json
from pathlib import Path

NB_PATH = Path("/home/devuser/interview-prep/fundamentals/05-hash-tables.ipynb")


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


def insert_before(nb: dict, anchor_id_or_idx, new_cells: list) -> None:
    """Insert before a cell. Idempotent on new-cell ids."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return
    if isinstance(anchor_id_or_idx, int):
        idx = anchor_id_or_idx
    else:
        idx = next(
            (i for i, c in enumerate(cells) if c.get("id") == anchor_id_or_idx),
            -1,
        )
        if idx < 0:
            raise ValueError(f"anchor cell id {anchor_id_or_idx!r} not found")
    for j, nc in enumerate(new_cells):
        cells.insert(idx + j, nc)


def find_mental_checklist_idx(nb: dict) -> int:
    for i, c in enumerate(nb["cells"]):
        src = c.get("source", "")
        if isinstance(src, list):
            src = "".join(src)
        if c.get("cell_type") == "markdown" and "Mental checklist" in src:
            return i
    raise ValueError("Could not locate 'Mental checklist' cell")


# === Exercise 1: complement lookup with frequency twist ===

EX1_MD = """## Try it yourself

A few warmups to drill the hash-table reflexes — complement lookup, frequency counting, and group-by-key. Skeletons return `None` until you fill them in; the test cells print a stub marker rather than crashing.

### Exercise 1 — Count pairs that sum to k

Given a list of integers `nums` and a target `k`, return the number of **unordered pairs** of distinct indices `(i, j)` with `nums[i] + nums[j] == k`. The hash-table trick: as you walk the list, count how many times the **complement** `k - x` has already been seen. **Target: O(n) time, O(n) space.**"""

EX1_SKEL = """def count_pairs_with_sum(nums, k):
    \"\"\"Number of unordered index pairs (i, j), i < j, with nums[i] + nums[j] == k.

    Target complexity: O(n) time, O(n) space.
    \"\"\"
    # Your code here
    pass
"""

EX1_TEST = """cases = [
    (([1, 5, 7, -1, 5], 6), 3),         # (1,5), (7,-1), (1,5) again
    (([1, 1, 1, 1], 2), 6),             # C(4, 2) = 6
    (([0, 0, 0], 0), 3),                # C(3, 2) = 3
    (([1, 2, 3, 4], 100), 0),
    (([], 5), 0),
    (([3], 6), 0),
]
ok = stub = bad = 0
for (nums, k), expected in cases:
    try:
        got = count_pairs_with_sum(nums, k)
    except Exception as e:
        print(f"  ✗ {(nums, k)!r:30} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {(nums, k)!r:30} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {(nums, k)!r:30} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {(nums, k)!r:30} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

# === Exercise 2: frequency counting + arg-max ===

EX2_MD = """### Exercise 2 — Most frequent element

Return the element that appears most often in `nums`. If there's a tie, return the one that appeared **first** in the input (so insertion order matters — perfect job for a plain `dict` or `Counter`, both of which preserve order). Return `None` if `nums` is empty. **Target: O(n) time, O(n) space.**"""

EX2_SKEL = """def most_frequent(nums):
    \"\"\"Most frequent element in nums; on ties, the one that appeared first. None if empty.

    Target complexity: O(n) time, O(n) space.
    \"\"\"
    # Your code here
    pass
"""

EX2_TEST = """cases = [
    ([1, 2, 2, 3, 3, 3], 3),
    ([1, 1, 2, 2], 1),                  # tie -> first-seen wins
    ([4, 5, 4, 5, 5, 4], 4),            # tie -> 4 appeared first
    (["a", "b", "a", "c", "b"], "a"),
    ([7], 7),
    ([], None),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = most_frequent(inp)
    except Exception as e:
        print(f"  ✗ {inp!r:30} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {inp!r:30} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {inp!r:30} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {inp!r:30} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

# === Exercise 3: group-by-key with defaultdict(list) ===

EX3_MD = """### Exercise 3 — Group strings by length

Given a list of strings, return a dict mapping each length to the list of strings of that length, **preserving input order within each group**. Classic `defaultdict(list)` territory: compute a key for each item, append to the bucket. **Target: O(n · k) time** (k = average string length, for `len`), **O(n) extra space.**"""

EX3_SKEL = """def group_by_length(words):
    \"\"\"Map length -> list of words of that length, preserving input order.

    Target complexity: O(n) time (treating len() as O(1)), O(n) space.
    \"\"\"
    # Your code here
    pass
"""

EX3_TEST = """cases = [
    (["hi", "bye", "no", "yes", "a"],
        {2: ["hi", "no"], 3: ["bye", "yes"], 1: ["a"]}),
    (["one", "two", "six"],
        {3: ["one", "two", "six"]}),
    ([""],
        {0: [""]}),
    ([],
        {}),
    (["a", "bb", "ccc", "dd", "e"],
        {1: ["a", "e"], 2: ["bb", "dd"], 3: ["ccc"]}),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = group_by_length(inp)
    except Exception as e:
        print(f"  ✗ {inp!r:30} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected != {} and expected is not None:
        print(f"  ·  {inp!r:30} stub (returned None)"); stub += 1
    elif got is None and (expected == {} or expected is None):
        # treat None on empty-expected as stub too, for clarity
        print(f"  ·  {inp!r:30} stub (returned None)"); stub += 1
    elif got == expected or (got is not None and dict(got) == expected):
        print(f"  ✓  {inp!r:30} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {inp!r:30} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


def main():
    nb = json.loads(NB_PATH.read_text())
    anchor = find_mental_checklist_idx(nb)

    new_cells = [
        md_cell("exercise-05-1-md", EX1_MD),
        code_cell("exercise-05-1-skel", EX1_SKEL),
        code_cell("exercise-05-1-test", EX1_TEST),
        md_cell("exercise-05-2-md", EX2_MD),
        code_cell("exercise-05-2-skel", EX2_SKEL),
        code_cell("exercise-05-2-test", EX2_TEST),
        md_cell("exercise-05-3-md", EX3_MD),
        code_cell("exercise-05-3-skel", EX3_SKEL),
        code_cell("exercise-05-3-test", EX3_TEST),
    ]

    insert_before(nb, anchor, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}")


if __name__ == "__main__":
    main()
