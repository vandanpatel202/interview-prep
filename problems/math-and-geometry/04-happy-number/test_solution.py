from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_happy_19():
    assert sol.isHappy(19) is True


def test_sample_2_not_happy_2():
    assert sol.isHappy(2) is False


# --- edge cases ---

def test_one_is_happy():
    assert sol.isHappy(1) is True


def test_seven_is_happy():
    assert sol.isHappy(7) is True


def test_large_not_happy():
    assert sol.isHappy(20) is False
