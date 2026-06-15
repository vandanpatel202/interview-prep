from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.numDecodings("12") == 2


def test_sample_2():
    assert sol.numDecodings("226") == 3


def test_sample_3_leading_zero():
    assert sol.numDecodings("06") == 0


# --- edge cases ---

def test_single_digit():
    assert sol.numDecodings("1") == 1


def test_zero_only():
    assert sol.numDecodings("0") == 0


def test_ten_is_one_way():
    assert sol.numDecodings("10") == 1


def test_internal_zero_breaks():
    assert sol.numDecodings("100") == 0
