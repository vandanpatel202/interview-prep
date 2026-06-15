from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]


def test_sample_2():
    assert sol.insert(
        [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]
    ) == [[1, 2], [3, 10], [12, 16]]


def test_sample_3_empty():
    assert sol.insert([], [5, 7]) == [[5, 7]]


# --- edge cases ---

def test_new_interval_before_all():
    assert sol.insert([[3, 5], [7, 9]], [1, 2]) == [[1, 2], [3, 5], [7, 9]]


def test_new_interval_after_all():
    assert sol.insert([[1, 2], [3, 5]], [6, 8]) == [[1, 2], [3, 5], [6, 8]]


def test_new_interval_covers_all():
    assert sol.insert([[2, 3], [5, 7]], [1, 10]) == [[1, 10]]
