from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.mergeTriplets([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]) is True


def test_sample_2_overshoots():
    assert sol.mergeTriplets([[3, 4, 5], [4, 5, 6]], [3, 2, 5]) is False


def test_sample_3():
    assert sol.mergeTriplets(
        [[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5]
    ) is True


# --- edge cases ---

def test_exact_match_present():
    assert sol.mergeTriplets([[1, 2, 3]], [1, 2, 3]) is True


def test_all_overshoot():
    assert sol.mergeTriplets([[10, 10, 10]], [5, 5, 5]) is False


def test_missing_component():
    assert sol.mergeTriplets([[1, 5, 5], [5, 1, 5]], [5, 5, 5]) is False
