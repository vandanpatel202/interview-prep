from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at outer level only — board row order is canonical (top to bottom)."""
    return sorted(results)


# --- sample cases from leetcode ---

def test_sample_1_n4():
    assert _canon(sol.solveNQueens(4)) == _canon(
        [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ]
    )


def test_sample_2_n1():
    assert _canon(sol.solveNQueens(1)) == _canon([["Q"]])


def test_sample_3_n2_impossible():
    assert sol.solveNQueens(2) == []


# --- edge cases ---

def test_n3_impossible():
    assert sol.solveNQueens(3) == []


def test_n5_count():
    # n=5 has 10 distinct solutions.
    result = sol.solveNQueens(5)
    assert len(result) == 10
    # Every board has 5 rows, each row 5 chars with exactly one 'Q'.
    for board in result:
        assert len(board) == 5
        for row in board:
            assert len(row) == 5
            assert row.count("Q") == 1


def test_n6_count():
    # n=6 has 4 distinct solutions.
    assert len(sol.solveNQueens(6)) == 4
