from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    sol.setZeroes(matrix)
    assert matrix == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_sample_2():
    matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    sol.setZeroes(matrix)
    assert matrix == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]


# --- edge cases ---

def test_no_zeros():
    matrix = [[1, 2], [3, 4]]
    sol.setZeroes(matrix)
    assert matrix == [[1, 2], [3, 4]]


def test_all_zeros():
    matrix = [[0, 0], [0, 0]]
    sol.setZeroes(matrix)
    assert matrix == [[0, 0], [0, 0]]


def test_single_cell_zero():
    matrix = [[0]]
    sol.setZeroes(matrix)
    assert matrix == [[0]]
