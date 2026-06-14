from copy import deepcopy

from solution import Solution

sol = Solution()


VALID_BOARD = [
    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
    [".", "9", "8", ".", ".", ".", ".", "6", "."],
    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
    [".", "6", ".", ".", ".", ".", "2", "8", "."],
    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
]


def _with(cell_r, cell_c, val, base=None):
    b = deepcopy(base if base is not None else VALID_BOARD)
    b[cell_r][cell_c] = val
    return b


# --- sample cases from leetcode ---

def test_sample_valid():
    assert sol.isValidSudoku(VALID_BOARD) is True


def test_sample_invalid_duplicate_in_column_and_box():
    # Setting board[0][0] from "5" to "8" creates an "8" duplicate
    # in column 0 (matches row 3) AND in the top-left 3×3 box.
    bad = _with(0, 0, "8")
    assert sol.isValidSudoku(bad) is False


# --- edge cases ---

def test_empty_board_is_valid():
    blank = [["." for _ in range(9)] for _ in range(9)]
    assert sol.isValidSudoku(blank) is True


def test_single_digit_is_valid():
    blank = [["." for _ in range(9)] for _ in range(9)]
    blank[4][4] = "5"
    assert sol.isValidSudoku(blank) is True


def test_duplicate_in_row_only():
    blank = [["." for _ in range(9)] for _ in range(9)]
    blank[0][0] = "1"
    blank[0][8] = "1"
    assert sol.isValidSudoku(blank) is False


def test_duplicate_in_column_only():
    blank = [["." for _ in range(9)] for _ in range(9)]
    blank[0][0] = "2"
    blank[8][0] = "2"
    assert sol.isValidSudoku(blank) is False


def test_duplicate_in_box_only():
    # Same 3×3 box but different row and column
    blank = [["." for _ in range(9)] for _ in range(9)]
    blank[0][0] = "9"
    blank[2][2] = "9"
    assert sol.isValidSudoku(blank) is False
