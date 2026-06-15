from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_sample_2():
    assert sol.lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4


def test_sample_3_all_equal():
    assert sol.lengthOfLIS([7, 7, 7, 7, 7, 7, 7]) == 1


# --- edge cases ---

def test_single_element():
    assert sol.lengthOfLIS([42]) == 1


def test_strictly_increasing():
    assert sol.lengthOfLIS([1, 2, 3, 4, 5]) == 5


def test_strictly_decreasing():
    assert sol.lengthOfLIS([5, 4, 3, 2, 1]) == 1
