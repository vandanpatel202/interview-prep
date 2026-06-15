from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minInterval(
        [[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]
    ) == [3, 3, 1, 4]


def test_sample_2_with_missing():
    assert sol.minInterval(
        [[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]
    ) == [2, -1, 4, 6]


def test_sample_3_single_interval():
    assert sol.minInterval([[1, 10]], [1, 10, 11]) == [10, 10, -1]


# --- edge cases ---

def test_query_before_all_intervals():
    assert sol.minInterval([[5, 10], [6, 9]], [1, 2]) == [-1, -1]


def test_single_point_intervals():
    assert sol.minInterval([[3, 3], [5, 5]], [3, 4, 5]) == [1, -1, 1]


def test_nested_intervals_prefer_smallest():
    # query=5 is contained by [1,10] (size 10), [3,7] (size 5), [4,6] (size 3)
    assert sol.minInterval([[1, 10], [3, 7], [4, 6]], [5]) == [3]
