from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minCostClimbingStairs([10, 15, 20]) == 15


def test_sample_2():
    assert sol.minCostClimbingStairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6


# --- edge cases ---

def test_all_zeros():
    assert sol.minCostClimbingStairs([0, 0, 0, 0]) == 0


def test_two_steps():
    assert sol.minCostClimbingStairs([5, 9]) == 5


def test_three_steps_pick_cheapest_start():
    assert sol.minCostClimbingStairs([0, 2, 3]) == 2
