from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.rob([2, 3, 2]) == 3


def test_sample_2():
    assert sol.rob([1, 2, 3, 1]) == 4


def test_sample_3():
    assert sol.rob([1, 2, 3]) == 3


# --- edge cases ---

def test_single_house():
    assert sol.rob([7]) == 7


def test_two_houses_pick_max():
    assert sol.rob([2, 10]) == 10


def test_longer_alternating():
    assert sol.rob([2, 7, 9, 3, 1]) == 11
