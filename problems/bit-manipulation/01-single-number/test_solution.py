from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.singleNumber([2, 2, 1]) == 1


def test_sample_2():
    assert sol.singleNumber([4, 1, 2, 1, 2]) == 4


def test_sample_3_single_element():
    assert sol.singleNumber([1]) == 1


# --- edge cases ---

def test_negative_unique():
    assert sol.singleNumber([-1, -1, -2]) == -2


def test_unique_at_start():
    assert sol.singleNumber([7, 3, 3, 5, 5]) == 7


def test_large_unique_value():
    assert sol.singleNumber([10, 20, 30, 10, 30]) == 20
