from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minCostConnectPoints([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) == 20


def test_sample_2():
    assert sol.minCostConnectPoints([[3, 12], [-2, 5], [-4, 1]]) == 18


def test_sample_3_single_point():
    assert sol.minCostConnectPoints([[0, 0]]) == 0


# --- edge cases ---

def test_two_points():
    assert sol.minCostConnectPoints([[0, 0], [1, 1]]) == 2


def test_collinear():
    assert sol.minCostConnectPoints([[0, 0], [1, 0], [2, 0], [3, 0]]) == 3


def test_negative_coords():
    assert sol.minCostConnectPoints([[-1000000, -1000000], [1000000, 1000000]]) == 4000000
