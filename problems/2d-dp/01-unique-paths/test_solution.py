from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.uniquePaths(3, 7) == 28


def test_sample_2():
    assert sol.uniquePaths(3, 2) == 3


def test_sample_3():
    assert sol.uniquePaths(7, 3) == 28


# --- edge cases ---

def test_single_cell():
    assert sol.uniquePaths(1, 1) == 1


def test_single_row():
    assert sol.uniquePaths(1, 10) == 1


def test_square_grid():
    assert sol.uniquePaths(4, 4) == 20
