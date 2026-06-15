from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at outer level only — cut order within a partition is canonical."""
    return sorted(results)


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.partition("aab")) == _canon([["a", "a", "b"], ["aa", "b"]])


def test_sample_2_single_char():
    assert _canon(sol.partition("a")) == _canon([["a"]])


def test_sample_3_aaba():
    assert _canon(sol.partition("aaba")) == _canon(
        [["a", "a", "b", "a"], ["a", "aba"], ["aa", "b", "a"]]
    )


# --- edge cases ---

def test_two_diff_chars():
    assert _canon(sol.partition("ab")) == _canon([["a", "b"]])


def test_all_same():
    assert _canon(sol.partition("aaa")) == _canon(
        [["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"]]
    )


def test_full_palindrome():
    result = sol.partition("aba")
    canon = _canon(result)
    assert ["a", "b", "a"] in canon
    assert ["aba"] in canon
    assert len(canon) == 2
