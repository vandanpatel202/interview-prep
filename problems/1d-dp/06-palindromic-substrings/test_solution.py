from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.countSubstrings("abc") == 3


def test_sample_2():
    assert sol.countSubstrings("aaa") == 6


def test_sample_3():
    assert sol.countSubstrings("aaaa") == 10


# --- edge cases ---

def test_single_char():
    assert sol.countSubstrings("z") == 1


def test_no_repeats():
    assert sol.countSubstrings("abcd") == 4


def test_mixed_palindromes():
    # "a","a","a","b","a","aa","aba"
    assert sol.countSubstrings("aabaa") == 9
