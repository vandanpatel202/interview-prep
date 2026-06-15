from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.maxProduct([2, 3, -2, 4]) == 6


def test_sample_2_with_zero():
    assert sol.maxProduct([-2, 0, -1]) == 0


def test_sample_3_two_negatives():
    assert sol.maxProduct([-2, 3, -4]) == 24


# --- edge cases ---

def test_single_element_negative():
    assert sol.maxProduct([-5]) == -5


def test_all_negatives_even_count():
    assert sol.maxProduct([-2, -3, -4, -5]) == 120


def test_zero_separator():
    assert sol.maxProduct([2, -5, -2, -4, 3]) == 24
