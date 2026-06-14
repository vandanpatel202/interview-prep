from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_anagram():
    assert sol.isAnagram("anagram", "nagaram") is True


def test_sample_not_anagram():
    assert sol.isAnagram("rat", "car") is False


# --- edge cases ---

def test_different_lengths():
    assert sol.isAnagram("a", "ab") is False


def test_same_string():
    assert sol.isAnagram("abc", "abc") is True


def test_single_char_equal():
    assert sol.isAnagram("a", "a") is True


def test_single_char_different():
    assert sol.isAnagram("a", "b") is False


def test_repeated_letters_differ():
    assert sol.isAnagram("aacc", "ccac") is False
