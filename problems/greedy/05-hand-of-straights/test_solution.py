from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.isNStraightHand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3) is True


def test_sample_2_too_big():
    assert sol.isNStraightHand([1, 2, 3, 4, 5], 4) is False


def test_sample_3_gaps():
    assert sol.isNStraightHand([8, 10, 12], 3) is False


# --- edge cases ---

def test_group_size_one():
    assert sol.isNStraightHand([1, 5, 9], 1) is True


def test_not_divisible():
    assert sol.isNStraightHand([1, 2, 3, 4], 3) is False


def test_duplicates_required():
    assert sol.isNStraightHand([1, 1, 2, 2, 3, 3], 3) is True
