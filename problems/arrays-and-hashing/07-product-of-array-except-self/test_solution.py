from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_no_zeros():
    assert sol.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]


def test_sample_with_zero():
    assert sol.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


# --- edge cases ---

def test_two_elements():
    assert sol.productExceptSelf([2, 3]) == [3, 2]


def test_two_negatives():
    assert sol.productExceptSelf([-2, -3]) == [-3, -2]


def test_multiple_zeros():
    # >=2 zeros → every position has at least one zero in the "rest"
    assert sol.productExceptSelf([0, 0, 3]) == [0, 0, 0]


def test_single_zero_at_end():
    assert sol.productExceptSelf([1, 2, 3, 0]) == [0, 0, 0, 6]


def test_all_ones():
    assert sol.productExceptSelf([1, 1, 1, 1]) == [1, 1, 1, 1]
