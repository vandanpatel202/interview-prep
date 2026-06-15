from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_found():
    assert sol.search([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_sample_2_not_found():
    assert sol.search([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_sample_3_single_element_miss():
    assert sol.search([1], 0) == -1


# --- edge cases ---

def test_single_element_hit():
    assert sol.search([1], 1) == 0


def test_not_rotated():
    assert sol.search([1, 2, 3, 4, 5], 4) == 3


def test_target_at_pivot():
    # pivot value (smallest) is at index 4.
    assert sol.search([4, 5, 6, 7, 0, 1, 2], 4) == 0


def test_target_just_before_pivot():
    assert sol.search([4, 5, 6, 7, 0, 1, 2], 7) == 3
