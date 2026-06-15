from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5


def test_sample_2_with_duplicates():
    assert sol.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_sample_3_single_element():
    assert sol.findKthLargest([1], 1) == 1


# --- edge cases ---

def test_k_equals_n_returns_min():
    assert sol.findKthLargest([7, 6, 5, 4, 3, 2, 1], 7) == 1


def test_k_equals_one_returns_max():
    assert sol.findKthLargest([7, 6, 5, 4, 3, 2, 1], 1) == 7


def test_all_equal():
    assert sol.findKthLargest([4, 4, 4, 4, 4], 3) == 4


def test_negatives():
    assert sol.findKthLargest([-1, -2, -3, -4, -5], 2) == -2


def test_already_sorted_ascending():
    assert sol.findKthLargest([1, 2, 3, 4, 5, 6], 3) == 4
