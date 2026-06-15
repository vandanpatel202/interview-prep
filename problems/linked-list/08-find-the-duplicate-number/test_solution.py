from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.findDuplicate([1, 3, 4, 2, 2]) == 2


def test_sample_2():
    assert sol.findDuplicate([3, 1, 3, 4, 2]) == 3


def test_sample_3_all_same():
    assert sol.findDuplicate([3, 3, 3, 3, 3]) == 3


# --- edge cases ---

def test_minimum_size():
    assert sol.findDuplicate([1, 1]) == 1


def test_duplicate_at_end():
    assert sol.findDuplicate([1, 2, 3, 4, 5, 5]) == 5


def test_duplicate_at_start():
    assert sol.findDuplicate([2, 2, 1, 3, 4]) == 2
