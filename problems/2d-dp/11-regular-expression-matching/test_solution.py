from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_false():
    assert sol.isMatch("aa", "a") is False


def test_sample_2_star_zero_or_more():
    assert sol.isMatch("aa", "a*") is True


def test_sample_3_dot_star():
    assert sol.isMatch("ab", ".*") is True


# --- edge cases ---

def test_complex_pattern():
    assert sol.isMatch("aab", "c*a*b") is True


def test_mismatch_extra_char():
    assert sol.isMatch("mississippi", "mis*is*p*.") is False


def test_dot_star_match_all():
    assert sol.isMatch("aaa", "a*a") is True
