from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minEatingSpeed([3, 6, 7, 11], 8) == 4


def test_sample_2_must_finish_each_pile_in_one_hour():
    assert sol.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30


def test_sample_3():
    assert sol.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23


# --- edge cases ---

def test_single_pile_lots_of_time():
    # 10 bananas, 10 hours -> speed 1 suffices.
    assert sol.minEatingSpeed([10], 10) == 1


def test_single_pile_one_hour():
    # 10 bananas, 1 hour -> must eat all at once.
    assert sol.minEatingSpeed([10], 1) == 10


def test_large_h_minimum_speed():
    # Plenty of time, answer is 1.
    assert sol.minEatingSpeed([1, 1, 1, 1], 10) == 1
