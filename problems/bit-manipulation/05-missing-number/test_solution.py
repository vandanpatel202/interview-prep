from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.missingNumber([3, 0, 1]) == 2


def test_sample_2():
    assert sol.missingNumber([0, 1]) == 2


def test_sample_3():
    assert sol.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8


# --- edge cases ---

def test_single_element_missing_zero():
    assert sol.missingNumber([1]) == 0


def test_single_element_missing_one():
    assert sol.missingNumber([0]) == 1


def test_missing_first():
    assert sol.missingNumber([1, 2, 3, 4, 5]) == 0
