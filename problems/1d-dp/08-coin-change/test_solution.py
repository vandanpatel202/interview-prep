from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.coinChange([1, 2, 5], 11) == 3


def test_sample_2_impossible():
    assert sol.coinChange([2], 3) == -1


def test_sample_3_zero_amount():
    assert sol.coinChange([1], 0) == 0


# --- edge cases ---

def test_exact_single_coin():
    assert sol.coinChange([1, 3, 4], 6) == 2  # 3+3


def test_large_coin_unused():
    assert sol.coinChange([186, 419, 83, 408], 6249) == 20


def test_coin_equals_amount():
    assert sol.coinChange([5, 10], 5) == 1
