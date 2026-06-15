"""Load this folder's solution.py as `solution` before the sibling test runs.

Each problem folder ships its own `solution.py`, so we explicitly load the
local one and inject it into sys.modules. The test file does
`from solution import Solution` (or `Codec`) and captures the reference at
import time, so later overwrites by other folders' conftests don't matter.
"""
import importlib.util
import sys
from pathlib import Path

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location("solution", _here / "solution.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
sys.modules["solution"] = _mod
