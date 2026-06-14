from solution import Solution

sol = Solution()


def _pair_equal(got, expected):
    """Two Sum allows any order; compare as sorted pairs."""
    return sorted(got) == sorted(expected)


# --- sample cases from leetcode ---

def test_sample_1():
    assert _pair_equal(sol.twoSum([2, 7, 11, 15], 9), [0, 1])


def test_sample_2():
    assert _pair_equal(sol.twoSum([3, 2, 4], 6), [1, 2])


def test_sample_3_duplicates():
    assert _pair_equal(sol.twoSum([3, 3], 6), [0, 1])


# --- edge cases ---

def test_negatives():
    assert _pair_equal(sol.twoSum([-3, 4, 3, 90], 0), [0, 2])


def test_pair_at_end():
    assert _pair_equal(sol.twoSum([1, 2, 3, 4, 5], 9), [3, 4])


def test_pair_at_start():
    assert _pair_equal(sol.twoSum([5, 4, 1, 2], 9), [0, 1])
