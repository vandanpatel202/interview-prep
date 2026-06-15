from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_basic():
    assert sol.checkValidString("()") is True


def test_sample_2_star_middle():
    assert sol.checkValidString("(*)") is True


def test_sample_3_star_as_open():
    assert sol.checkValidString("(*))") is True


# --- edge cases ---

def test_all_stars():
    assert sol.checkValidString("****") is True


def test_unmatched_open():
    assert sol.checkValidString("(((") is False


def test_unmatched_close():
    assert sol.checkValidString(")(") is False
