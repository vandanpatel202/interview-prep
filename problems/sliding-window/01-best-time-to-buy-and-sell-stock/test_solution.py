from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.maxProfit([7, 1, 5, 3, 6, 4]) == 5


def test_sample_2_descending():
    assert sol.maxProfit([7, 6, 4, 3, 1]) == 0


def test_sample_3():
    assert sol.maxProfit([2, 4, 1]) == 2


# --- edge cases ---

def test_single_day():
    assert sol.maxProfit([5]) == 0


def test_two_days_profit():
    assert sol.maxProfit([1, 2]) == 1


def test_min_at_end():
    assert sol.maxProfit([3, 2, 6, 5, 0, 3]) == 4
