from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.jump([2, 3, 1, 1, 4]) == 2


def test_sample_2():
    assert sol.jump([2, 3, 0, 1, 4]) == 2


def test_sample_3_single():
    assert sol.jump([1]) == 0


# --- edge cases ---

def test_already_at_end():
    assert sol.jump([0]) == 0


def test_one_big_jump():
    assert sol.jump([5, 1, 1, 1, 1, 1]) == 1


def test_step_by_step():
    assert sol.jump([1, 1, 1, 1]) == 3
