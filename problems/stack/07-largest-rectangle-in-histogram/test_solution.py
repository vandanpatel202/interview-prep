from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10


def test_sample_2():
    assert sol.largestRectangleArea([2, 4]) == 4


def test_sample_3():
    assert sol.largestRectangleArea([2, 1, 2]) == 3


# --- edge cases ---

def test_single_bar():
    assert sol.largestRectangleArea([7]) == 7


def test_all_equal():
    assert sol.largestRectangleArea([3, 3, 3, 3]) == 12


def test_strictly_increasing():
    # Best is bar 4 across 2 cols (height 4, width 2) = 8, vs bar 3 across 3 cols = 9.
    assert sol.largestRectangleArea([1, 2, 3, 4, 5]) == 9


def test_with_zero():
    assert sol.largestRectangleArea([2, 0, 2]) == 2
