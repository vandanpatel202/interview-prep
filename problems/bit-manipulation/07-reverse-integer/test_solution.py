from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.reverse(123) == 321


def test_sample_2_negative():
    assert sol.reverse(-123) == -321


def test_sample_3_trailing_zero():
    assert sol.reverse(120) == 21


# --- edge cases ---

def test_zero():
    assert sol.reverse(0) == 0


def test_overflow_positive():
    # 1534236469 reversed is 9646324351, which is > 2^31 - 1.
    assert sol.reverse(1534236469) == 0


def test_overflow_negative():
    # -2147483648 reversed would overflow.
    assert sol.reverse(-2147483648) == 0
