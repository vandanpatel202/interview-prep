from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3


def test_sample_2():
    assert sol.carFleet(10, [3], [3]) == 1


def test_sample_3():
    assert sol.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1


# --- edge cases ---

def test_no_catch_up():
    # Each car ahead is faster, so nobody catches up.
    assert sol.carFleet(10, [0, 2, 4], [1, 2, 3]) == 3


def test_two_cars_meet_exactly_at_target():
    # Car at 0 speed 2 reaches 10 in 5s; car at 5 speed 1 reaches 10 in 5s -> one fleet.
    assert sol.carFleet(10, [0, 5], [2, 1]) == 1


def test_empty():
    assert sol.carFleet(10, [], []) == 0
