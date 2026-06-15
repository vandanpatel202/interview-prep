from solution import Solution

sol = Solution()


BOARD_LC = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
]


# --- sample cases from leetcode ---

def test_sample_1_abcced():
    assert sol.exist([row[:] for row in BOARD_LC], "ABCCED") is True


def test_sample_2_see():
    assert sol.exist([row[:] for row in BOARD_LC], "SEE") is True


def test_sample_3_abcb_reuse():
    # Would require reusing the 'B' cell.
    assert sol.exist([row[:] for row in BOARD_LC], "ABCB") is False


# --- edge cases ---

def test_single_cell_match():
    assert sol.exist([["A"]], "A") is True


def test_single_cell_no_match():
    assert sol.exist([["A"]], "B") is False


def test_word_longer_than_board():
    # 4 cells total, asking for a 5-letter word — impossible.
    board = [["A", "B"], ["C", "D"]]
    assert sol.exist(board, "ABCDA") is False
