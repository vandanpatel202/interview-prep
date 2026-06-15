# interview-prep

A structured, test-driven workspace for working through the **NeetCode 150** problem set and supporting interview material. Each problem ships with a write-up, a skeleton you fill in, and a pytest suite that turns green when your solution is correct.

---

## Quickstart

```bash
# install deps (creates .venv automatically)
uv sync

# run every test (red until you start solving)
uv run pytest

# focus on one problem
uv run pytest problems/arrays-and-hashing/01-contains-duplicate/

# focus on one whole category
uv run pytest problems/arrays-and-hashing/

# open a pattern notebook (requires jupyter — add it on demand)
uv add --dev jupyterlab
uv run jupyter lab study-notes/01-arrays-and-hashing.ipynb
```

---

## Repository layout

```
interview-prep/
├── pyproject.toml          # uv project + pytest config
├── conftest.py             # makes src/ importable from anywhere
├── src/interview_prep/
│   └── datastructures/     # ListNode, TreeNode, etc. (added per category as needed)
├── fundamentals/           # Jupyter notebooks — DSA refresher (read these first if rusty)
│   ├── 01-complexity-and-big-o.ipynb
│   └── 02-arrays-and-strings.ipynb
├── study-notes/            # Jupyter notebooks — one per NeetCode pattern
│   ├── 01-arrays-and-hashing.ipynb
│   └── 02-two-pointers.ipynb
└── problems/               # one folder per category, then one per problem
    └── arrays-and-hashing/
        └── 01-contains-duplicate/
            ├── problem.md         # statement, constraints, examples, collapsible hints
            ├── solution.py        # skeleton — you fill this in
            ├── test_solution.py   # public samples + edge cases
            ├── notes.md           # blank — your write-up after solving
            └── conftest.py        # local plumbing (don't touch)
```

**The split between `problems/` and `study-notes/` is intentional:**
- `problems/` is *practice* — write code, run tests, iterate.
- `study-notes/` is *learning* — when to reach for a pattern, complexity tradeoffs, worked walkthroughs.

---

## The per-problem workflow

For each problem, do roughly this:

1. **Read `problem.md`** — understand the problem and constraints. *Do not expand the hints yet.*
2. **Read `test_solution.py`** — skim the cases to see what shape of input/output is expected and what edges are being checked.
3. **Design before coding.** Whiteboard or talk through the approach out loud. Decide on a brute force first, then the optimization. State target time/space.
4. **Implement `solution.py`.** The skeleton raises `NotImplementedError` — replace it.
5. **Run the tests:**
   ```bash
   uv run pytest problems/arrays-and-hashing/01-contains-duplicate/ -v
   ```
6. **Iterate** until green. If you're stuck for >10–15 minutes, expand a hint in `problem.md`.
7. **Write `notes.md`** while it's fresh:
   - approach taken
   - why it works (the key insight)
   - actual time/space complexity
   - any gotcha that bit you
   - related problems
8. **Optional but powerful:** delete your solution a week later and re-solve from scratch.

---

## The pattern-notebook workflow

`study-notes/01-arrays-and-hashing.ipynb` (and future siblings) cover *the pattern itself* — when it applies, why it works, what makes one variant harder than another.

Two reasonable orders:

- **Notebook-first** — read the notebook end-to-end, then solve the category's problems with the pattern in mind. Better when the pattern is new to you.
- **Problems-first** — solve 1–2 problems by feel, then read the notebook to consolidate. Better when you've seen the pattern before and want to verify your mental model.

Either way, **don't skip the notebook**. Pattern recognition is what gets you fast on novel problems.

---

## Running tests — useful flags

| Command | Use it when |
|---|---|
| `uv run pytest` | Run everything (most fail until you solve them) |
| `uv run pytest -x` | Stop at first failure |
| `uv run pytest -k two_sum` | Run any test whose name contains `two_sum` |
| `uv run pytest --lf` | Re-run only the tests that failed last time |
| `uv run pytest -v` | Verbose — show each test name |
| `uv run pytest <path> -v` | Focus on one problem or category |

The pytest config (`pyproject.toml`) auto-discovers everything under `problems/` and `tests/`.

---

## How the test cases were chosen

Each `test_solution.py` contains:

- **Sample cases from LeetCode** — the public examples shown in the problem statement.
- **Edge cases** — empty input, single element, all-same, negatives, max-constraint sizes, "the thing that breaks naive code."

LeetCode's full hidden judge suite is **not** public — these tests are the best practical approximation. If a solution passes locally and you want extra confidence, paste it into LeetCode for the real judge run.

---

## Adding a new problem (later, when we expand beyond Arrays & Hashing)

1. Create `problems/<category>/<NN>-<kebab-case-name>/`
2. Add the four files: `problem.md`, `solution.py`, `test_solution.py`, `notes.md`
3. Copy `conftest.py` from any existing problem folder (3 lines — loads the local `solution.py`)
4. Run `uv run pytest <new folder>/` to verify discovery

Use the existing Arrays & Hashing problems as templates.

---

## Tips for actually getting better at this

- **Time-box.** ~20 min for Easy, ~40 min for Medium, ~60 min for Hard. If you're past the box, look at a hint or take a peek at a solution and treat it as a learning rep rather than a "I failed" rep.
- **Always state complexity before you code.** "I'm going for O(n) time, O(n) space using a hash set." Saying it out loud forces you to confirm an approach exists.
- **Write the brute force first**, even just in a comment. It's the baseline you'll be improving against, and interviewers often *want* to see it.
- **Re-solve, don't re-read.** Re-doing a problem from scratch a week later cements it. Re-reading your old solution does not.
- **The `notes.md` files are the gold.** When you do a final review pass before an interview, those notes (your own, in your own words) are worth more than re-reading the problem statements.

---

## Roadmap

Currently scaffolded:

- [x] Arrays & Hashing (9 problems) + pattern notebook
- [x] Two Pointers (5 problems) + pattern notebook

To do (the other 16 categories of NeetCode 150):

- [ ] Sliding Window
- [ ] Stack
- [ ] Binary Search
- [ ] Linked List
- [ ] Trees
- [ ] Tries
- [ ] Heap / Priority Queue
- [ ] Backtracking
- [ ] Graphs
- [ ] Advanced Graphs
- [ ] 1-D Dynamic Programming
- [ ] 2-D Dynamic Programming
- [ ] Greedy
- [ ] Intervals
- [ ] Math & Geometry
- [ ] Bit Manipulation
