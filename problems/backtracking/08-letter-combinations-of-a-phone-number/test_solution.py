from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive list of strings — sort."""
    return sorted(results)


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.letterCombinations("23")) == _canon(
        ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    )


def test_sample_2_empty():
    assert sol.letterCombinations("") == []


def test_sample_3_single_digit():
    assert _canon(sol.letterCombinations("2")) == _canon(["a", "b", "c"])


# --- edge cases ---

def test_digit_7_four_letters():
    # 7 maps to "pqrs" — 4 letters.
    assert _canon(sol.letterCombinations("7")) == _canon(["p", "q", "r", "s"])


def test_digit_9_four_letters():
    # 9 maps to "wxyz" — 4 letters.
    assert _canon(sol.letterCombinations("9")) == _canon(["w", "x", "y", "z"])


def test_three_digits_count():
    # "234" -> 3 * 3 * 3 = 27 combinations.
    result = sol.letterCombinations("234")
    assert len(result) == 27
    assert len(set(result)) == 27
    assert all(len(s) == 3 for s in result)
