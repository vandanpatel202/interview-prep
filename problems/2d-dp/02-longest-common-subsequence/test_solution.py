from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.longestCommonSubsequence("abcde", "ace") == 3


def test_sample_2():
    assert sol.longestCommonSubsequence("abc", "abc") == 3


def test_sample_3_no_common():
    assert sol.longestCommonSubsequence("abc", "def") == 0


# --- edge cases ---

def test_single_char_match():
    assert sol.longestCommonSubsequence("a", "a") == 1


def test_single_char_no_match():
    assert sol.longestCommonSubsequence("a", "b") == 0


def test_subsequence_not_substring():
    assert sol.longestCommonSubsequence("bsbininm", "jmjkbkjkv") == 1
