from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.maxProfit([1, 2, 3, 0, 2]) == 3


def test_sample_2():
    assert sol.maxProfit([1]) == 0


def test_sample_3():
    assert sol.maxProfit([1, 2, 4]) == 3


# --- edge cases ---

def test_monotonically_decreasing():
    assert sol.maxProfit([5, 4, 3, 2, 1]) == 0


def test_two_days_profit():
    assert sol.maxProfit([1, 2]) == 1


def test_all_equal():
    assert sol.maxProfit([3, 3, 3, 3]) == 0
