from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.longestIncreasingPath([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) == 4


def test_sample_2_no_diagonal():
    assert sol.longestIncreasingPath([[3, 4, 5], [3, 2, 6], [2, 2, 1]]) == 4


def test_sample_3_single_cell():
    assert sol.longestIncreasingPath([[1]]) == 1


# --- edge cases ---

def test_single_row_increasing():
    assert sol.longestIncreasingPath([[1, 2, 3, 4, 5]]) == 5


def test_single_column_decreasing():
    assert sol.longestIncreasingPath([[5], [4], [3], [2], [1]]) == 5


def test_all_equal():
    assert sol.longestIncreasingPath([[7, 7], [7, 7]]) == 1
