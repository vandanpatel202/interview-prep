from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.climbStairs(2) == 2


def test_sample_2():
    assert sol.climbStairs(3) == 3


def test_sample_3():
    assert sol.climbStairs(5) == 8


# --- edge cases ---

def test_one_step():
    assert sol.climbStairs(1) == 1


def test_larger():
    assert sol.climbStairs(10) == 89


def test_max_constraint():
    assert sol.climbStairs(45) == 1836311903
