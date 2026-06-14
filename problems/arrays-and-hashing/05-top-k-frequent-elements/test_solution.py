from solution import Solution

sol = Solution()


def _set_equal(got, expected):
    """Output order is unspecified."""
    return sorted(got) == sorted(expected)


# --- sample cases from leetcode ---

def test_sample_1():
    assert _set_equal(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2), [1, 2])


def test_sample_single():
    assert _set_equal(sol.topKFrequent([1], 1), [1])


# --- edge cases ---

def test_k_equals_unique_count():
    assert _set_equal(sol.topKFrequent([1, 2, 3, 4], 4), [1, 2, 3, 4])


def test_all_same_value():
    assert _set_equal(sol.topKFrequent([5, 5, 5, 5], 1), [5])


def test_negative_values():
    assert _set_equal(sol.topKFrequent([-1, -1, -2, -2, -2, 3], 2), [-1, -2])


def test_clear_winners():
    # 7 appears 4x, 2 appears 3x, 9 appears 2x — top 2 unambiguous
    nums = [7, 7, 7, 7, 2, 2, 2, 9, 9, 1]
    assert _set_equal(sol.topKFrequent(nums, 2), [7, 2])
