from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_has_duplicate():
    assert sol.containsDuplicate([1, 2, 3, 1]) is True


def test_sample_all_unique():
    assert sol.containsDuplicate([1, 2, 3, 4]) is False


def test_sample_many_duplicates():
    assert sol.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True


# --- edge cases ---

def test_single_element():
    assert sol.containsDuplicate([1]) is False


def test_two_equal():
    assert sol.containsDuplicate([7, 7]) is True


def test_negative_values():
    assert sol.containsDuplicate([-1, -2, -3, -1]) is True


def test_large_unique():
    assert sol.containsDuplicate(list(range(1000))) is False
