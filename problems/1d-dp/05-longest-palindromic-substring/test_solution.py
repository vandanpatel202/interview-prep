from solution import Solution

sol = Solution()


def _is_palindrome(t: str) -> bool:
    return t == t[::-1]


def _valid_longest(result: str, s: str, expected_length: int) -> bool:
    """Accept any substring of `s` that is a palindrome of the expected length."""
    return (
        isinstance(result, str)
        and len(result) == expected_length
        and result in s
        and _is_palindrome(result)
    )


# --- sample cases from leetcode ---

def test_sample_1_babad():
    # "bab" and "aba" both valid
    assert _valid_longest(sol.longestPalindrome("babad"), "babad", 3)


def test_sample_2_cbbd():
    assert sol.longestPalindrome("cbbd") == "bb"


def test_sample_3_single_char():
    assert sol.longestPalindrome("a") == "a"


# --- edge cases ---

def test_all_same_chars():
    assert sol.longestPalindrome("aaaa") == "aaaa"


def test_no_repeats_returns_single_char():
    result = sol.longestPalindrome("abcd")
    assert _valid_longest(result, "abcd", 1)


def test_full_string_palindrome():
    assert sol.longestPalindrome("racecar") == "racecar"
