"""Add inline practice exercises to fundamentals/09-recursion.ipynb.

Inserts a `## Try it yourself` section (3 exercises) just before the
"Mental checklist" markdown cell. Index-based, idempotent.
"""
import json
from pathlib import Path

ROOT = Path("/home/devuser/interview-prep/fundamentals")
NB_PATH = ROOT / "09-recursion.ipynb"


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


def insert_before(nb: dict, idx: int, new_cells: list) -> None:
    """Insert new_cells at position `idx` (i.e. before the current cell at idx).
    Idempotent on new-cell ids."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells if c.get("id") is not None}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return  # already patched
    for j, nc in enumerate(new_cells):
        cells.insert(idx + j, nc)


def find_cell_index_by_text(nb: dict, needle: str) -> int:
    for i, c in enumerate(nb["cells"]):
        src = c.get("source", "")
        if isinstance(src, list):
            src = "".join(src)
        if needle in src:
            return i
    raise ValueError(f"no cell containing {needle!r}")


# === Section header ===

TRY_HEADER_MD = """## Try it yourself

Three warmups to drill the recursion mindset: base case first, trust the recursive call, watch the complexity. Stubs return `None` (or do nothing) — the test cells won't crash on an unfinished stub, they just report it."""


# === Exercise 1: memoized fib ===

EX1_MD = """### Exercise 1 — Memoized Fibonacci

Implement `fib(n)` returning the n-th Fibonacci number (`fib(0) = 0`, `fib(1) = 1`). Use memoization so it runs in **O(n) time, O(n) space** — naive double recursion would be O(2ⁿ). A `dict` keyed by `n`, or `@lru_cache`, both work."""

EX1_CODE = """def fib(n):
    \"\"\"Return the n-th Fibonacci number using memoization.

    Time: O(n)   Space: O(n) memo + O(n) stack.
    \"\"\"
    # Your code here
    pass
"""

EX1_TEST = """def _canon(x):
    if isinstance(x, list) and x and isinstance(x[0], list):
        return sorted(sorted(r) for r in x)
    return x

cases = [(0, 0), (1, 1), (2, 1), (10, 55), (20, 6765)]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = fib(inp)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif _canon(got) == _canon(expected):
        print(f"  ✓  fib({inp}) → {expected!r}"); ok += 1
    else:
        print(f"  ✗  fib({inp}) got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


# === Exercise 2: subsets (power set) ===

EX2_MD = """### Exercise 2 — All subsets (power set)

Given a list of distinct integers `nums`, return all `2ⁿ` subsets. Order of subsets and order within each subset doesn't matter — the test canonicalizes by sorting. **Target: O(2ⁿ · n) time, O(n) recursion depth.**"""

EX2_CODE = """def subsets(nums):
    \"\"\"Return every subset of `nums` (the power set).

    Time: O(2^n * n)   Space: O(n) recursion depth (+ O(2^n * n) output).
    \"\"\"
    # Your code here
    return None
"""

EX2_TEST = """def _canon(x):
    if isinstance(x, list) and x and isinstance(x[0], list):
        return sorted(sorted(r) for r in x)
    return x

cases = [
    ([], [[]]),
    ([1], [[], [1]]),
    ([1, 2], [[], [1], [2], [1, 2]]),
    ([1, 2, 3], [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = subsets(inp)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif _canon(got) == _canon(expected):
        print(f"  ✓  subsets({inp}) → {len(expected)} subsets"); ok += 1
    else:
        print(f"  ✗  subsets({inp}) got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


# === Exercise 3: letter combinations (simple backtracking) ===

EX3_MD = """### Exercise 3 — Phone-pad letter combinations

Given a string of digits 2-9, return all possible letter combinations the digits could spell on a classic phone keypad (`2 → abc`, `3 → def`, …, `9 → wxyz`). Return `[]` for an empty input. Classic choose-recurse-unchoose backtracking. **Target: O(4ⁿ · n) time, O(n) recursion depth** (n = number of digits)."""

EX3_CODE = """def letter_combinations(digits):
    \"\"\"All letter combinations the digit string could represent on a phone keypad.

    Time: O(4^n * n)   Space: O(n) recursion depth.
    \"\"\"
    # phone = {
    #     '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
    #     '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz',
    # }
    # Your code here
    return None
"""

EX3_TEST = """def _canon(x):
    if isinstance(x, list) and x and isinstance(x[0], list):
        return sorted(sorted(r) for r in x)
    if isinstance(x, list):
        return sorted(x)
    return x

cases = [
    ("", []),
    ("2", ["a", "b", "c"]),
    ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
    ("7", ["p", "q", "r", "s"]),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = letter_combinations(inp)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif _canon(got) == _canon(expected):
        print(f"  ✓  letter_combinations({inp!r}) → {len(expected)} combos"); ok += 1
    else:
        print(f"  ✗  letter_combinations({inp!r}) got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


def main():
    nb = json.loads(NB_PATH.read_text())
    target_idx = find_cell_index_by_text(nb, "Mental checklist before writing a recursive function")

    new_cells = [
        md_cell("cell-tryit-header", TRY_HEADER_MD),
        md_cell("cell-tryit-ex1-md", EX1_MD),
        code_cell("cell-tryit-ex1-code", EX1_CODE),
        code_cell("cell-tryit-ex1-test", EX1_TEST),
        md_cell("cell-tryit-ex2-md", EX2_MD),
        code_cell("cell-tryit-ex2-code", EX2_CODE),
        code_cell("cell-tryit-ex2-test", EX2_TEST),
        md_cell("cell-tryit-ex3-md", EX3_MD),
        code_cell("cell-tryit-ex3-code", EX3_CODE),
        code_cell("cell-tryit-ex3-test", EX3_TEST),
    ]
    insert_before(nb, target_idx, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}")


if __name__ == "__main__":
    main()
