"""Add a `## Try it yourself` section with 2-3 practice exercises to
06-trees.ipynb, inserted just before the "Mental checklist" markdown cell.

Each exercise is three cells: a markdown prompt, a skeleton code cell with
docstring + `pass`, and a test cell that prints check/stub/fail markers
without raising when the function returns None.

Idempotent: re-running won't duplicate cells (insert_after checks ids).
"""
import json
from pathlib import Path

ROOT = Path("/home/devuser/interview-prep/fundamentals")
NB_PATH = ROOT / "06-trees.ipynb"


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

Short warmups to drill the recursive shape — base case for `None`, recurse on both children, combine. The `TreeNode` class and `build_tree(level_order_list)` helper from earlier in the notebook are already in scope; reuse them.

Each test cell prints check / stub / fail per case and a summary at the end. Stubs (`pass`) are fine — they just show up as `stub` until you fill the body in."""

SECTION_CELL = md_cell("exercise-06-section-md", SECTION_MD)


# === exercise 1: count_nodes ===

EX1_MD = """### Exercise 1 — count all nodes

Return the total number of nodes in a binary tree. Base case: an empty tree has 0 nodes. Recursive case: `1 + count_nodes(left) + count_nodes(right)`.

**Complexity:** O(n) time (visit every node once), O(h) space for the recursion stack."""

EX1_CODE = '''def count_nodes(root):
    """Return the total number of nodes in the tree.

    Time: O(n)   Space: O(h) for recursion stack.
    """
    # Your code here
    pass
'''

EX1_TEST = '''cases = [
    (build_tree([3, 9, 20, None, None, 15, 7]), 5),
    (build_tree([]), 0),
    (build_tree([1]), 1),
    (build_tree([1, 2, 3, 4, 5]), 5),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = count_nodes(inp)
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


# === exercise 2: count_leaves ===

EX2_MD = """### Exercise 2 — count leaves

Return the number of **leaf** nodes (nodes with no children). The base case is now two-layered: `None` returns 0, *and* a node with both children `None` returns 1.

**Complexity:** O(n) time, O(h) space."""

EX2_CODE = '''def count_leaves(root):
    """Return the number of leaf nodes (both children None).

    Time: O(n)   Space: O(h).
    """
    # Your code here
    pass
'''

EX2_TEST = '''cases = [
    (build_tree([3, 9, 20, None, None, 15, 7]), 3),   # 9, 15, 7
    (build_tree([]), 0),
    (build_tree([1]), 1),                              # the root is a leaf
    (build_tree([1, 2, 3, 4, 5]), 3),                  # 4, 5, 3
    (build_tree([1, 2, None, 3, None, 4]), 1),         # skewed-ish, only 4 is a leaf
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = count_leaves(inp)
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


# === exercise 3: sum_tree ===

EX3_MD = """### Exercise 3 — sum of all values

Return the sum of every `node.val` in the tree. Same recursive shape: base case `None` returns 0, otherwise `node.val + sum_tree(left) + sum_tree(right)`. This is the template behind a *lot* of tree DP problems (subtree sums, path sums, …).

**Complexity:** O(n) time, O(h) space."""

EX3_CODE = '''def sum_tree(root):
    """Return the sum of all node values.

    Time: O(n)   Space: O(h).
    """
    # Your code here
    pass
'''

EX3_TEST = '''cases = [
    (build_tree([3, 9, 20, None, None, 15, 7]), 54),
    (build_tree([]), 0),
    (build_tree([1]), 1),
    (build_tree([1, 2, 3, 4, 5]), 15),
    (build_tree([-1, -2, -3]), -6),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = sum_tree(inp)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected != 0:
        # treat None as a stub only when the expected answer is non-zero;
        # an actual `return 0` is a legit answer for the empty tree.
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
'''


def main() -> None:
    nb = json.loads(NB_PATH.read_text())
    mc_idx = find_mental_checklist_index(nb)
    # Insert immediately before "Mental checklist" — i.e., after the previous cell.
    target_idx = mc_idx - 1

    new_cells = [
        SECTION_CELL,
        md_cell("exercise-06-1-md", EX1_MD),
        code_cell("exercise-06-1-code", EX1_CODE),
        code_cell("exercise-06-1-test", EX1_TEST),
        md_cell("exercise-06-2-md", EX2_MD),
        code_cell("exercise-06-2-code", EX2_CODE),
        code_cell("exercise-06-2-test", EX2_TEST),
        md_cell("exercise-06-3-md", EX3_MD),
        code_cell("exercise-06-3-code", EX3_CODE),
        code_cell("exercise-06-3-test", EX3_TEST),
    ]

    insert_after(nb, target_idx, new_cells)
    NB_PATH.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"patched {NB_PATH.name}: inserted {len(new_cells)} cells before 'Mental checklist'")


if __name__ == "__main__":
    main()
