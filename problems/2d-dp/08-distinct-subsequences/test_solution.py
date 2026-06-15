from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.numDistinct("rabbbit", "rabbit") == 3


def test_sample_2():
    assert sol.numDistinct("babgbag", "bag") == 5


def test_sample_3_empty_target():
    assert sol.numDistinct("abc", "") == 1


# --- edge cases ---

def test_target_longer_than_source():
    assert sol.numDistinct("ab", "abc") == 0


def test_identical_strings():
    assert sol.numDistinct("abc", "abc") == 1


def test_no_match():
    assert sol.numDistinct("abc", "d") == 0
