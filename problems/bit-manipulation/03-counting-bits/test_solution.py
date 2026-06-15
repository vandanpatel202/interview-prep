from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.countBits(2) == [0, 1, 1]


def test_sample_2():
    assert sol.countBits(5) == [0, 1, 1, 2, 1, 2]


def test_sample_3_zero():
    assert sol.countBits(0) == [0]


# --- edge cases ---

def test_one():
    assert sol.countBits(1) == [0, 1]


def test_power_of_two_boundary():
    # Through 8 = 1000
    assert sol.countBits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]


def test_length_correct():
    n = 16
    result = sol.countBits(n)
    assert len(result) == n + 1
    assert result[16] == 1
    assert result[15] == 4
