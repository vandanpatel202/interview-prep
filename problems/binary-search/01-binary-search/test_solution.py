from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_sample_2_not_found():
    assert sol.search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_sample_3_single_element_hit():
    assert sol.search([5], 5) == 0


# --- edge cases ---

def test_single_element_miss():
    assert sol.search([5], 2) == -1


def test_target_at_start():
    assert sol.search([1, 2, 3, 4, 5], 1) == 0


def test_target_at_end():
    assert sol.search([1, 2, 3, 4, 5], 5) == 4
