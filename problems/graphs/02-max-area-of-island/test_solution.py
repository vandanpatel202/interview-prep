from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    grid = [
        [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
        [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    ]
    assert sol.maxAreaOfIsland(grid) == 6


def test_sample_2_all_water():
    assert sol.maxAreaOfIsland([[0, 0, 0, 0, 0, 0, 0, 0]]) == 0


# --- edge cases ---

def test_full_land():
    assert sol.maxAreaOfIsland([[1, 1], [1, 1]]) == 4


def test_single_land_cell():
    assert sol.maxAreaOfIsland([[1]]) == 1


def test_multiple_islands_pick_max():
    grid = [
        [1, 1, 0, 0, 0],
        [1, 0, 0, 1, 1],
        [0, 0, 0, 1, 1],
        [0, 1, 0, 0, 0],
    ]
    assert sol.maxAreaOfIsland(grid) == 4
