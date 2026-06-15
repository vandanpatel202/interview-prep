from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.canPartition([1, 5, 11, 5]) is True


def test_sample_2():
    assert sol.canPartition([1, 2, 3, 5]) is False


def test_sample_3():
    assert sol.canPartition([2, 2, 1, 1]) is True


# --- edge cases ---

def test_single_element_cannot_partition():
    assert sol.canPartition([1]) is False


def test_two_equal_elements():
    assert sol.canPartition([3, 3]) is True


def test_odd_total_sum():
    assert sol.canPartition([1, 2, 5]) is False
