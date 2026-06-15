from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minDistance("horse", "ros") == 3


def test_sample_2():
    assert sol.minDistance("intention", "execution") == 5


def test_sample_3_empty_source():
    assert sol.minDistance("", "abc") == 3


# --- edge cases ---

def test_both_empty():
    assert sol.minDistance("", "") == 0


def test_identical():
    assert sol.minDistance("abc", "abc") == 0


def test_empty_target():
    assert sol.minDistance("abc", "") == 3
