from solution import Solution

sol = Solution()

EPS = 1e-5


# --- sample cases from leetcode ---

def test_sample_1():
    assert abs(sol.myPow(2.0, 10) - 1024.0) < EPS


def test_sample_2():
    assert abs(sol.myPow(2.1, 3) - 9.261) < EPS


def test_sample_3_negative_exponent():
    assert abs(sol.myPow(2.0, -2) - 0.25) < EPS


# --- edge cases ---

def test_zero_exponent():
    assert abs(sol.myPow(3.7, 0) - 1.0) < EPS


def test_one_exponent():
    assert abs(sol.myPow(5.5, 1) - 5.5) < EPS


def test_large_negative_exponent():
    assert abs(sol.myPow(2.0, -10) - (1.0 / 1024.0)) < EPS
