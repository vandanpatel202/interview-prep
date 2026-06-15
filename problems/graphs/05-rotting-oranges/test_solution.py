from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
    assert sol.orangesRotting(grid) == 4


def test_sample_2_unreachable():
    grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
    assert sol.orangesRotting(grid) == -1


def test_sample_3_no_fresh():
    assert sol.orangesRotting([[0, 2]]) == 0


# --- edge cases ---

def test_all_empty():
    assert sol.orangesRotting([[0]]) == 0


def test_only_fresh_no_rotten():
    assert sol.orangesRotting([[1, 1, 1]]) == -1


def test_single_rotten_propagates():
    grid = [[2, 1, 1, 1, 1]]
    assert sol.orangesRotting(grid) == 4
