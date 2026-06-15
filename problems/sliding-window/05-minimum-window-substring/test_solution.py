from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minWindow("ADOBECODEBANC", "ABC") == "BANC"


def test_sample_2_single_char():
    assert sol.minWindow("a", "a") == "a"


def test_sample_3_impossible():
    assert sol.minWindow("a", "aa") == ""


# --- edge cases ---

def test_t_longer_than_s():
    assert sol.minWindow("a", "ab") == ""


def test_exact_match():
    assert sol.minWindow("abc", "abc") == "abc"


def test_duplicates_required():
    assert sol.minWindow("aaabbbccc", "abc") == "abbbc"


def test_case_sensitive():
    # 'A' and 'a' are distinct characters
    assert sol.minWindow("aA", "Aa") == "aA"
