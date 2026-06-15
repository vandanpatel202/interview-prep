from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_single_island():
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]
    assert sol.numIslands(grid) == 1


def test_sample_2_three_islands():
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert sol.numIslands(grid) == 3


# --- edge cases ---

def test_single_water_cell():
    assert sol.numIslands([["0"]]) == 0


def test_single_land_cell():
    assert sol.numIslands([["1"]]) == 1


def test_diagonal_not_connected():
    grid = [
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ]
    assert sol.numIslands(grid) == 5
