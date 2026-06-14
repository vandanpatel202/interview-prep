from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_classic():
    assert sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6


def test_sample_skyline():
    assert sol.trap([4, 2, 0, 3, 2, 5]) == 9


# --- edge cases ---

def test_single_bar():
    assert sol.trap([5]) == 0


def test_two_bars():
    assert sol.trap([2, 5]) == 0


def test_flat():
    assert sol.trap([3, 3, 3, 3]) == 0


def test_monotonically_increasing():
    assert sol.trap([1, 2, 3, 4, 5]) == 0


def test_monotonically_decreasing():
    assert sol.trap([5, 4, 3, 2, 1]) == 0


def test_simple_valley():
    # walls of height 3, valley dips to 0 once between them
    assert sol.trap([3, 0, 3]) == 3


def test_uneven_walls():
    # left wall 5, right wall 2 — water bounded by 2 across the dip
    assert sol.trap([5, 0, 0, 2]) == 4
