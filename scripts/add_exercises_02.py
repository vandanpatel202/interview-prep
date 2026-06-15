"""Add inline practice exercises to 02-arrays-and-strings.ipynb.

Inserts a `## Try it yourself` section with 3 exercises (warmup, core, stretch)
immediately before the "Mental checklist" markdown cell. Idempotent — re-running
is a no-op once the exercise cell IDs are present.
"""
import json
from pathlib import Path

NB_PATH = Path("/home/devuser/interview-prep/fundamentals/02-arrays-and-strings.ipynb")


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


# === exercise content ===

HEADER_MD = """## Try it yourself

Three exercises that exercise the core skills above: in-place two-pointer work,
prefix sums, and a sliding window. Each skeleton returns `None` so the test
cell prints `stub` instead of crashing — fill in the body and re-run."""

# --- Exercise 1: warmup — reverse a list in place ---
EX1_MD = """### Exercise 1 (warmup): reverse a list in place

Reverse a list **in place** with two pointers — no slicing, no extra list.
Mutate `arr` and return it. **Target: O(n) time, O(1) extra space.**"""

EX1_SKEL = """def reverse_inplace(arr):
    \"\"\"Reverse `arr` in place using two pointers.

    Contract: mutates `arr` and returns it. No new list allocation.
    Complexity target: O(n) time, O(1) extra space.
    \"\"\"
    # Your code here
    pass
"""

EX1_TEST = """cases = [
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([1, 2], [2, 1]),
    ([7], [7]),
    ([], []),
]
ok = stub = bad = 0
for inp, expected in cases:
    arr = list(inp)  # fresh copy so we can show original in error messages
    try:
        got = reverse_inplace(arr)
    except Exception as e:
        print(f"  ✗ {inp!r:20} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None and expected != []:
        print(f"  ·  {inp!r:20} stub (returned None)"); stub += 1
    elif got is None and arr == expected:
        # Allowed: mutated in place but returned None. Count as stub to nudge `return arr`.
        print(f"  ·  {inp!r:20} stub (mutated correctly but returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {inp!r:20} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {inp!r:20} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

# --- Exercise 2: core — prefix-sum range queries ---
EX2_MD = """### Exercise 2 (core): range sum with a prefix-sum array

Given a list `nums` and a list of `(l, r)` inclusive index pairs, return the
sum of `nums[l..r]` for each query. Precompute prefix sums once so each query
is O(1). **Target: O(n + q) total time, O(n) extra space.**"""

EX2_SKEL = """def range_sums(nums, queries):
    \"\"\"Return [sum(nums[l..r]) for (l, r) in queries] using a prefix-sum array.

    Contract: build prefix sums in O(n), answer each query in O(1).
    Complexity target: O(n + q) time, O(n) extra space.
    \"\"\"
    # Your code here
    pass
"""

EX2_TEST = """cases = [
    (([1, 2, 3, 4, 5], [(0, 4), (1, 3), (2, 2)]), [15, 9, 3]),
    (([10, -2, 3, 0, 7], [(0, 0), (0, 4), (3, 4)]), [10, 18, 7]),
    (([5], [(0, 0)]), [5]),
    (([1, 1, 1, 1], []), []),
]
ok = stub = bad = 0
for (nums, queries), expected in cases:
    label = f"n={len(nums)}, q={len(queries)}"
    try:
        got = range_sums(nums, queries)
    except Exception as e:
        print(f"  ✗ {label:20} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        # Empty-query case has expected=[] (not None); treat returning None as stub.
        print(f"  ·  {label:20} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {label:20} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {label:20} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

# --- Exercise 3: stretch — longest substring without repeating characters ---
EX3_MD = """### Exercise 3 (stretch): longest substring without repeating characters

Classic sliding window (LC #3). Return the length of the longest substring of
`s` with all distinct characters. Use a left/right pointer and a `set` (or
`dict` of last-seen index) so each character is visited O(1) times on average.
**Target: O(n) time, O(min(n, Σ)) extra space where Σ is the alphabet size.**"""

EX3_SKEL = """def longest_unique_substring(s):
    \"\"\"Length of the longest substring of `s` with all distinct characters.

    Contract: single left-to-right pass with a sliding window.
    Complexity target: O(n) time, O(min(n, alphabet)) extra space.
    \"\"\"
    # Your code here
    pass
"""

EX3_TEST = """cases = [
    ("abcabcbb", 3),    # "abc"
    ("bbbbb", 1),       # "b"
    ("pwwkew", 3),      # "wke"
    ("", 0),
    ("dvdf", 3),        # "vdf"
    ("abcdef", 6),      # whole string
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = longest_unique_substring(inp)
    except Exception as e:
        print(f"  ✗ {inp!r:20} raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  {inp!r:20} stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  {inp!r:20} → {expected!r}"); ok += 1
    else:
        print(f"  ✗  {inp!r:20} got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


NEW_CELLS = [
    md_cell("exercise-02-header", HEADER_MD),
    md_cell("exercise-02-md", EX1_MD),
    code_cell("exercise-02-skel", EX1_SKEL),
    code_cell("exercise-02-test", EX1_TEST),
    md_cell("exercise-02-md-2", EX2_MD),
    code_cell("exercise-02-skel-2", EX2_SKEL),
    code_cell("exercise-02-test-2", EX2_TEST),
    md_cell("exercise-02-md-3", EX3_MD),
    code_cell("exercise-02-skel-3", EX3_SKEL),
    code_cell("exercise-02-test-3", EX3_TEST),
]


def main() -> None:
    nb = json.loads(NB_PATH.read_text())
    cells = nb["cells"]

    existing_ids = {c.get("id") for c in cells}
    new_ids = {nc["id"] for nc in NEW_CELLS}
    if new_ids & existing_ids:
        print(f"exercise cells already present in {NB_PATH.name} — no-op")
        return

    # Find the "Mental checklist" markdown cell by scanning sources.
    target_idx = None
    for i, c in enumerate(cells):
        if c.get("cell_type") != "markdown":
            continue
        src = c.get("source", "")
        text = "".join(src) if isinstance(src, list) else src
        if "Mental checklist" in text:
            target_idx = i
            break
    if target_idx is None:
        raise SystemExit("could not find 'Mental checklist' cell")

    for j, nc in enumerate(NEW_CELLS):
        cells.insert(target_idx + j, nc)

    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(
        f"inserted {len(NEW_CELLS)} cells before 'Mental checklist' "
        f"(was index {target_idx}, now index {target_idx + len(NEW_CELLS)})"
    )


if __name__ == "__main__":
    main()
