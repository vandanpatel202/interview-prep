from solution import Solution

sol = Solution()


def _same_set(got, expected):
    """Order doesn't matter; compare as sorted lists."""
    return sorted(got) == sorted(expected)


# --- sample cases from leetcode ---

def test_sample_n_3():
    assert _same_set(
        sol.generateParenthesis(3),
        ["((()))", "(()())", "(())()", "()(())", "()()()"],
    )


def test_sample_n_1():
    assert _same_set(sol.generateParenthesis(1), ["()"])


def test_sample_n_2():
    assert _same_set(sol.generateParenthesis(2), ["(())", "()()"])


# --- edge cases ---

def test_count_n_4():
    # Catalan number C(4) = 14
    result = sol.generateParenthesis(4)
    assert len(result) == 14
    assert len(set(result)) == 14  # all unique
    assert all(len(s) == 8 for s in result)


def test_all_valid_n_5():
    # Every generated string must be balanced.
    for s in sol.generateParenthesis(5):
        depth = 0
        for c in s:
            depth += 1 if c == "(" else -1
            assert depth >= 0
        assert depth == 0
