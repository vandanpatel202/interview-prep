from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_reachable():
    assert sol.canJump([2, 3, 1, 1, 4]) is True


def test_sample_2_blocked():
    assert sol.canJump([3, 2, 1, 0, 4]) is False


def test_sample_3_single():
    assert sol.canJump([0]) is True


# --- edge cases ---

def test_all_zeros_but_one():
    assert sol.canJump([1, 0, 0]) is False


def test_big_first_jump():
    assert sol.canJump([5, 0, 0, 0, 0, 0]) is True


def test_two_elements_blocked():
    assert sol.canJump([0, 1]) is False
