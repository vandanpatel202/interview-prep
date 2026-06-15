from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_true():
    assert sol.isInterleave("aabcc", "dbbca", "aadbbcbcac") is True


def test_sample_2_false():
    assert sol.isInterleave("aabcc", "dbbca", "aadbbbaccc") is False


def test_sample_3_all_empty():
    assert sol.isInterleave("", "", "") is True


# --- edge cases ---

def test_one_empty():
    assert sol.isInterleave("", "abc", "abc") is True


def test_length_mismatch():
    assert sol.isInterleave("a", "b", "abc") is False


def test_one_empty_mismatch():
    assert sol.isInterleave("", "abc", "abd") is False
