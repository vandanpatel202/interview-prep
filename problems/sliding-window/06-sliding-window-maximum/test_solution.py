from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]


def test_sample_2_single_element():
    assert sol.maxSlidingWindow([1], 1) == [1]


def test_sample_3_k_equals_one():
    assert sol.maxSlidingWindow([1, -1], 1) == [1, -1]


# --- edge cases ---

def test_k_equals_length():
    assert sol.maxSlidingWindow([4, 2, 5, 1, 3], 5) == [5]


def test_all_same():
    assert sol.maxSlidingWindow([7, 7, 7, 7], 2) == [7, 7, 7]


def test_strictly_decreasing():
    assert sol.maxSlidingWindow([5, 4, 3, 2, 1], 3) == [5, 4, 3]


def test_strictly_increasing():
    assert sol.maxSlidingWindow([1, 2, 3, 4, 5], 3) == [3, 4, 5]
