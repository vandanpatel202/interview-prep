from solution import Solution

sol = Solution()


def _normalize(result):
    """Sort by start so callers don't have to return a specific order."""
    return sorted(result)


# --- sample cases from leetcode ---

def test_sample_1():
    assert _normalize(sol.merge([[1, 3], [2, 6], [8, 10], [15, 18]])) == [
        [1, 6], [8, 10], [15, 18]
    ]


def test_sample_2_touching():
    assert _normalize(sol.merge([[1, 4], [4, 5]])) == [[1, 5]]


def test_sample_3_unsorted_input():
    assert _normalize(sol.merge([[1, 4], [0, 4]])) == [[0, 4]]


# --- edge cases ---

def test_single_interval():
    assert _normalize(sol.merge([[1, 5]])) == [[1, 5]]


def test_all_overlap_into_one():
    assert _normalize(sol.merge([[1, 10], [2, 3], [4, 8], [5, 9]])) == [[1, 10]]


def test_disjoint_intervals():
    assert _normalize(sol.merge([[1, 2], [3, 4], [5, 6]])) == [
        [1, 2], [3, 4], [5, 6]
    ]
