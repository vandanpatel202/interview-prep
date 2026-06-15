from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.evalRPN(["2", "1", "+", "3", "*"]) == 9


def test_sample_2():
    assert sol.evalRPN(["4", "13", "5", "/", "+"]) == 6


def test_sample_3():
    tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
    assert sol.evalRPN(tokens) == 22


# --- edge cases ---

def test_single_number():
    assert sol.evalRPN(["42"]) == 42


def test_negative_division_truncates_toward_zero():
    # 7 / -2 should be -3 with truncation, not -4 with floor.
    assert sol.evalRPN(["7", "-2", "/"]) == -3


def test_subtraction_order():
    # 5 - 3 = 2, not 3 - 5
    assert sol.evalRPN(["5", "3", "-"]) == 2
