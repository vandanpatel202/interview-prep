"""Add inline practice exercises to 03-linked-lists.ipynb.

Inserts a '## Try it yourself' section with 3 fundamental warmup exercises
(find middle value, count length, merge two sorted lists) immediately before
the existing 'Mental checklist' markdown cell. Idempotent on cell ids.
"""
import json
from pathlib import Path

NB = Path("/home/devuser/interview-prep/fundamentals/03-linked-lists.ipynb")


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


def insert_before(nb: dict, anchor_pred, new_cells: list) -> None:
    """Insert new_cells immediately before the first cell matching anchor_pred."""
    cells = nb["cells"]
    existing_ids = {c.get("id") for c in cells}
    if all(nc["id"] in existing_ids for nc in new_cells):
        return  # already patched
    idx = next((i for i, c in enumerate(cells) if anchor_pred(c)), -1)
    if idx < 0:
        raise ValueError("anchor cell not found")
    for j, nc in enumerate(new_cells):
        cells.insert(idx + j, nc)


SECTION_HEADER = """## Try it yourself

Three fast warmups for the core pointer reflexes. Each skeleton starts as a stub
(`pass`) — the tests below treat that as 'stub', not failure, so you can wire one
up at a time. Fuller LeetCode-style problems live under `problems/linked-list/`.
"""

EX1_MD = """### Exercise 1 — middle value

Return the **value** of the middle node (for even length, the second middle).
Use the fast/slow two-pointer walk from Idiom 2 — no length pass, no list copy.
Target: **O(n) time, O(1) space**, single pass.
"""

EX1_SKEL = """def find_middle_val(head):
    \"\"\"Return the middle node's value. Even length -> second middle. O(n) / O(1).\"\"\"
    # Your code here
    pass
"""

EX1_TEST = """cases = [
    (from_list([1, 2, 3, 4, 5]), 3),
    (from_list([1, 2, 3, 4, 5, 6]), 4),   # even length -> second middle
    (from_list([1]), 1),
    (from_list([1, 2]), 2),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = find_middle_val(inp)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected is not None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

EX2_MD = """### Exercise 2 — count the length

Return the number of nodes. The whole exercise is the walking pattern:
`while head is not None: ... head = head.next`. Handle the empty list (`None` head -> 0).
Target: **O(n) time, O(1) space**.
"""

EX2_SKEL = """def count_length(head):
    \"\"\"Return the number of nodes in the list. O(n) / O(1).\"\"\"
    # Your code here
    pass
"""

EX2_TEST = """cases = [
    (from_list([1, 2, 3, 4, 5]), 5),
    (from_list([42]), 1),
    (from_list([]), 0),                    # empty list -> None head -> 0
    (from_list([7, 7, 7, 7]), 4),
]
ok = stub = bad = 0
for inp, expected in cases:
    try:
        got = count_length(inp)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None:
        print(f"  ·  stub (returned None)"); stub += 1
    elif got == expected:
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""

EX3_MD = """### Exercise 3 — merge two sorted lists

Given two sorted heads `a` and `b`, splice them into one sorted list and return the head.
Reach for a **dummy head + tail pointer** (Idiom 1) so you never special-case the front.
Splice existing nodes — don't allocate new ones. Target: **O(n + m) time, O(1) space**.
"""

EX3_SKEL = """def merge_sorted(a, b):
    \"\"\"Merge two sorted linked lists into one sorted list. O(n+m) / O(1).\"\"\"
    # Your code here
    pass
"""

EX3_TEST = """cases = [
    ((from_list([1, 3, 5]), from_list([2, 4, 6])), [1, 2, 3, 4, 5, 6]),
    ((from_list([]), from_list([1, 2, 3])), [1, 2, 3]),       # one empty
    ((from_list([1, 2, 3]), from_list([])), [1, 2, 3]),
    ((from_list([]), from_list([])), []),                     # both empty
    ((from_list([1, 1, 2]), from_list([1, 3])), [1, 1, 1, 2, 3]),
]
ok = stub = bad = 0
for (a, b), expected in cases:
    try:
        got = merge_sorted(a, b)
    except Exception as e:
        print(f"  ✗ raised {type(e).__name__}: {e}"); bad += 1; continue
    if got is None and expected != []:
        print(f"  ·  stub (returned None)"); stub += 1
        continue
    got_list = to_list(got) if got is not None else []
    if got_list == expected:
        print(f"  ✓  → {expected!r}"); ok += 1
    else:
        print(f"  ✗  got {got_list!r}, expected {expected!r}"); bad += 1
print(f"\\n{ok}/{len(cases)} passed, {stub} stub, {bad} failed")
"""


def find_mental_checklist(cell: dict) -> bool:
    if cell.get("cell_type") != "markdown":
        return False
    src = cell.get("source", "")
    text = src if isinstance(src, str) else "".join(src)
    return "Mental checklist" in text


def main() -> None:
    nb = json.loads(NB.read_text())
    new_cells = [
        md_cell("exercise-03-section", SECTION_HEADER),
        md_cell("exercise-03-1-md", EX1_MD),
        code_cell("exercise-03-1-skel", EX1_SKEL),
        code_cell("exercise-03-1-test", EX1_TEST),
        md_cell("exercise-03-2-md", EX2_MD),
        code_cell("exercise-03-2-skel", EX2_SKEL),
        code_cell("exercise-03-2-test", EX2_TEST),
        md_cell("exercise-03-3-md", EX3_MD),
        code_cell("exercise-03-3-skel", EX3_SKEL),
        code_cell("exercise-03-3-test", EX3_TEST),
    ]
    insert_before(nb, find_mental_checklist, new_cells)
    NB.write_text(json.dumps(nb, indent=1) + "\n")
    print("patched 03-linked-lists.ipynb")


if __name__ == "__main__":
    main()
