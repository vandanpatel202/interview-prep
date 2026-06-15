from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_small():
    assert sol.multiply("2", "3") == "6"


def test_sample_2_mid():
    assert sol.multiply("123", "456") == "56088"


# --- edge cases ---

def test_zero_factor():
    assert sol.multiply("0", "12345") == "0"


def test_both_zero():
    assert sol.multiply("0", "0") == "0"


def test_large():
    assert sol.multiply("999", "999") == "998001"


def test_asymmetric_lengths():
    assert sol.multiply("9133", "9") == "82197"
