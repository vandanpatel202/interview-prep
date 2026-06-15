from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_sample_2_single():
    assert sol.maxSubArray([1]) == 1


def test_sample_3():
    assert sol.maxSubArray([5, 4, -1, 7, 8]) == 23


# --- edge cases ---

def test_all_negative():
    assert sol.maxSubArray([-3, -2, -5, -1, -4]) == -1


def test_all_positive():
    assert sol.maxSubArray([1, 2, 3, 4]) == 10


def test_single_negative():
    assert sol.maxSubArray([-5]) == -5
