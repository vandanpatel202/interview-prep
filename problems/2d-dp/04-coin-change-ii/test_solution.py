from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.change(5, [1, 2, 5]) == 4


def test_sample_2_impossible():
    assert sol.change(3, [2]) == 0


def test_sample_3():
    assert sol.change(10, [10]) == 1


# --- edge cases ---

def test_amount_zero():
    assert sol.change(0, [1, 2, 5]) == 1


def test_single_coin_one():
    assert sol.change(5, [1]) == 1


def test_larger_amount():
    assert sol.change(500, [1, 2, 5]) == 12701
