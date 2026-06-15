from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_sample_2():
    assert sol.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


def test_sample_3():
    assert sol.dailyTemperatures([30, 60, 90]) == [1, 1, 0]


# --- edge cases ---

def test_single_day():
    assert sol.dailyTemperatures([50]) == [0]


def test_strictly_decreasing():
    assert sol.dailyTemperatures([90, 80, 70, 60]) == [0, 0, 0, 0]


def test_all_equal():
    assert sol.dailyTemperatures([50, 50, 50, 50]) == [0, 0, 0, 0]
