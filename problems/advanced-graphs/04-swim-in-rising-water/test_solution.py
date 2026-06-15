from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.swimInWater([[0, 2], [1, 3]]) == 3


def test_sample_2():
    grid = [
        [0, 1, 2, 3, 4],
        [24, 23, 22, 21, 5],
        [12, 13, 14, 15, 16],
        [11, 17, 18, 19, 20],
        [10, 9, 8, 7, 6],
    ]
    assert sol.swimInWater(grid) == 16


def test_sample_3_single_cell():
    assert sol.swimInWater([[0]]) == 0


# --- edge cases ---

def test_start_is_max():
    # max elevation is at start, the answer is at least that value
    assert sol.swimInWater([[3, 0], [1, 2]]) == 3


def test_straight_path():
    # 1x4 path: must wait until the highest elevation along the way
    assert sol.swimInWater([[0, 1, 2, 3]]) == 3


def test_2x2_diagonal():
    assert sol.swimInWater([[3, 2], [0, 1]]) == 3
