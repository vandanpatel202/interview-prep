from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_square():
    assert sol.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


def test_sample_2_wide():
    assert sol.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [
        1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7
    ]


# --- edge cases ---

def test_single_row():
    assert sol.spiralOrder([[1, 2, 3]]) == [1, 2, 3]


def test_single_column():
    assert sol.spiralOrder([[1], [2], [3]]) == [1, 2, 3]


def test_single_cell():
    assert sol.spiralOrder([[7]]) == [7]
