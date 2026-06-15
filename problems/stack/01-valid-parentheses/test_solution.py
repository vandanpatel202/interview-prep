from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_simple_pair():
    assert sol.isValid("()") is True


def test_sample_all_types():
    assert sol.isValid("()[]{}") is True


def test_sample_mismatched():
    assert sol.isValid("(]") is False


# --- edge cases ---

def test_single_open():
    assert sol.isValid("(") is False


def test_single_close():
    assert sol.isValid("]") is False


def test_nested():
    assert sol.isValid("{[()]}") is True


def test_wrong_order():
    assert sol.isValid("([)]") is False
