from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_panama():
    assert sol.isPalindrome("A man, a plan, a canal: Panama") is True


def test_sample_race_a_car():
    assert sol.isPalindrome("race a car") is False


def test_sample_blank():
    assert sol.isPalindrome(" ") is True


# --- edge cases ---

def test_single_letter():
    assert sol.isPalindrome("a") is True


def test_only_non_alphanumeric():
    assert sol.isPalindrome(".,!?") is True


def test_mixed_case_letters_only():
    assert sol.isPalindrome("RaceCar") is True


def test_alphanumeric_with_digits():
    # "0P" → lowercased "0p" — not a palindrome (a classic gotcha)
    assert sol.isPalindrome("0P") is False


def test_palindrome_with_digits():
    assert sol.isPalindrome("12321") is True
