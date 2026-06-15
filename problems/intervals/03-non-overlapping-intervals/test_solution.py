from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1


def test_sample_2_all_duplicates():
    assert sol.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2


def test_sample_3_touching_only():
    assert sol.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0


# --- edge cases ---

def test_single_interval():
    assert sol.eraseOverlapIntervals([[1, 5]]) == 0


def test_nested_intervals():
    # [1,100] contains the smaller ones; greedy keeps the small ones, removes the big.
    assert sol.eraseOverlapIntervals([[1, 100], [11, 22], [1, 11], [2, 12]]) == 2


def test_all_disjoint():
    assert sol.eraseOverlapIntervals([[1, 2], [3, 4], [5, 6], [7, 8]]) == 0
