from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3


def test_sample_2_all_same():
    assert sol.lengthOfLongestSubstring("bbbbb") == 1


def test_sample_3():
    assert sol.lengthOfLongestSubstring("pwwkew") == 3


# --- edge cases ---

def test_empty():
    assert sol.lengthOfLongestSubstring("") == 0


def test_single_char():
    assert sol.lengthOfLongestSubstring("a") == 1


def test_all_unique():
    assert sol.lengthOfLongestSubstring("abcdef") == 6


def test_with_spaces_and_symbols():
    assert sol.lengthOfLongestSubstring(" !@#$ ") == 5
