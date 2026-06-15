from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.findMin([3, 4, 5, 1, 2]) == 1


def test_sample_2():
    assert sol.findMin([4, 5, 6, 7, 0, 1, 2]) == 0


def test_sample_3_not_rotated():
    assert sol.findMin([11, 13, 15, 17]) == 11


# --- edge cases ---

def test_single_element():
    assert sol.findMin([5]) == 5


def test_two_elements_rotated():
    assert sol.findMin([2, 1]) == 1


def test_rotation_by_one():
    assert sol.findMin([7, 1, 2, 3, 4, 5, 6]) == 1


def test_with_negatives():
    assert sol.findMin([3, 4, -2, -1, 0, 1, 2]) == -2
