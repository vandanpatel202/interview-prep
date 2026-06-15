from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_found():
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert sol.searchMatrix(matrix, 3) is True


def test_sample_2_not_found():
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert sol.searchMatrix(matrix, 13) is False


def test_sample_3_single_cell_hit():
    assert sol.searchMatrix([[1]], 1) is True


# --- edge cases ---

def test_single_cell_miss():
    assert sol.searchMatrix([[1]], 2) is False


def test_target_smaller_than_min():
    matrix = [[5, 7, 9], [11, 13, 15]]
    assert sol.searchMatrix(matrix, 1) is False


def test_target_larger_than_max():
    matrix = [[5, 7, 9], [11, 13, 15]]
    assert sol.searchMatrix(matrix, 100) is False


def test_target_last_cell():
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert sol.searchMatrix(matrix, 60) is True
