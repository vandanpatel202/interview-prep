from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.canCompleteCircuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3


def test_sample_2_impossible():
    assert sol.canCompleteCircuit([2, 3, 4], [3, 4, 3]) == -1


def test_sample_3():
    assert sol.canCompleteCircuit([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]) == 4


# --- edge cases ---

def test_single_station_ok():
    assert sol.canCompleteCircuit([5], [4]) == 0


def test_single_station_no():
    assert sol.canCompleteCircuit([3], [4]) == -1


def test_start_at_zero():
    assert sol.canCompleteCircuit([4, 5, 2, 6, 5, 3], [3, 2, 7, 3, 2, 9]) == -1
