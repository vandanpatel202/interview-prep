from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.findTargetSumWays([1, 1, 1, 1, 1], 3) == 5


def test_sample_2():
    assert sol.findTargetSumWays([1], 1) == 1


def test_sample_3_negative_target():
    assert sol.findTargetSumWays([1], -1) == 1


# --- edge cases ---

def test_impossible_target():
    assert sol.findTargetSumWays([1, 2, 3], 100) == 0


def test_zeros_double_count():
    # With a zero, both +0 and -0 count as distinct expressions
    assert sol.findTargetSumWays([0, 0, 0, 0, 0, 0, 0, 0, 1], 1) == 256


def test_single_zero_target_zero():
    assert sol.findTargetSumWays([0], 0) == 2
