"""Verify that every fundamentals notebook is valid JSON and that its code cells
all execute without raising. Each notebook runs in its own fresh namespace.

Usage: uv run python scripts/verify_notebooks.py
"""
from __future__ import annotations

import io
import json
import sys
import traceback
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path


def verify(nb_path: Path) -> tuple[bool, str]:
    # 1. valid JSON
    try:
        nb = json.loads(nb_path.read_text())
    except json.JSONDecodeError as e:
        return False, f"invalid JSON: {e}"

    # 2. minimal nbformat sanity
    if "cells" not in nb:
        return False, "no 'cells' key"

    # 3. run every code cell in a fresh namespace
    ns: dict = {"__name__": "__main__"}
    for i, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") != "code":
            continue
        source = "".join(cell.get("source", []))
        if not source.strip():
            continue
        try:
            # Swallow stdout/stderr — we only care about exceptions
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                exec(compile(source, f"{nb_path.name}:cell{i}", "exec"), ns)
        except Exception:
            tb = traceback.format_exc(limit=2)
            return False, f"cell {i} raised:\n{tb}"

    code_cells = sum(1 for c in nb["cells"] if c.get("cell_type") == "code")
    return True, f"ok ({len(nb['cells'])} cells, {code_cells} code)"


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    fundamentals = sorted((root / "fundamentals").glob("*.ipynb"))
    if not fundamentals:
        print("no notebooks found", file=sys.stderr)
        return 1

    failures = 0
    for nb in fundamentals:
        ok, msg = verify(nb)
        marker = "PASS" if ok else "FAIL"
        print(f"[{marker}] {nb.name:42s} {msg}")
        if not ok:
            failures += 1

    print()
    print(f"{len(fundamentals) - failures}/{len(fundamentals)} notebooks pass")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
