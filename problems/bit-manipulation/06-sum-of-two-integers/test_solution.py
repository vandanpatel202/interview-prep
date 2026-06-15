from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.getSum(1, 2) == 3


def test_sample_2():
    assert sol.getSum(2, 3) == 5


def test_sample_3_negatives_cancel():
    assert sol.getSum(-1, 1) == 0


# --- edge cases ---

def test_both_zero():
    assert sol.getSum(0, 0) == 0


def test_both_negative():
    assert sol.getSum(-5, -7) == -12


def test_mixed_signs_negative_result():
    assert sol.getSum(-100, 50) == -50
