from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.characterReplacement("ABAB", 2) == 4


def test_sample_2():
    assert sol.characterReplacement("AABABBA", 1) == 4


def test_sample_3():
    assert sol.characterReplacement("ABCDE", 1) == 2


# --- edge cases ---

def test_single_char():
    assert sol.characterReplacement("A", 0) == 1


def test_k_zero_all_same():
    assert sol.characterReplacement("AAAA", 0) == 4


def test_k_covers_all():
    assert sol.characterReplacement("ABCD", 4) == 4
