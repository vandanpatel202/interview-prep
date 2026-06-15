from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    board = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"],
    ]
    expected = [
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "O", "X", "X"],
    ]
    sol.solve(board)
    assert board == expected


def test_sample_2_single_x():
    board = [["X"]]
    sol.solve(board)
    assert board == [["X"]]


def test_sample_3_all_o_border():
    board = [["O", "O"], ["O", "O"]]
    sol.solve(board)
    assert board == [["O", "O"], ["O", "O"]]


# --- edge cases ---

def test_single_o_in_interior():
    board = [
        ["X", "X", "X"],
        ["X", "O", "X"],
        ["X", "X", "X"],
    ]
    expected = [
        ["X", "X", "X"],
        ["X", "X", "X"],
        ["X", "X", "X"],
    ]
    sol.solve(board)
    assert board == expected


def test_o_connected_to_border_survives():
    board = [
        ["X", "O", "X"],
        ["X", "O", "X"],
        ["X", "X", "X"],
    ]
    expected = [
        ["X", "O", "X"],
        ["X", "O", "X"],
        ["X", "X", "X"],
    ]
    sol.solve(board)
    assert board == expected
