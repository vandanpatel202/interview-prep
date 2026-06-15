from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.plusOne([1, 2, 3]) == [1, 2, 4]


def test_sample_2():
    assert sol.plusOne([4, 3, 2, 1]) == [4, 3, 2, 2]


def test_sample_3_single_nine():
    assert sol.plusOne([9]) == [1, 0]


# --- edge cases ---

def test_all_nines():
    assert sol.plusOne([9, 9, 9]) == [1, 0, 0, 0]


def test_trailing_nine_carry():
    assert sol.plusOne([1, 2, 9]) == [1, 3, 0]


def test_single_zero():
    assert sol.plusOne([0]) == [1]
