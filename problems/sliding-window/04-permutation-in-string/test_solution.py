from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_true():
    assert sol.checkInclusion("ab", "eidbaooo") is True


def test_sample_2_false():
    assert sol.checkInclusion("ab", "eidboaoo") is False


def test_sample_3_true():
    assert sol.checkInclusion("adc", "dcda") is True


# --- edge cases ---

def test_s1_longer_than_s2():
    assert sol.checkInclusion("abcd", "abc") is False


def test_identical_strings():
    assert sol.checkInclusion("abc", "abc") is True


def test_single_char_present():
    assert sol.checkInclusion("a", "ba") is True


def test_single_char_absent():
    assert sol.checkInclusion("z", "abcdef") is False
