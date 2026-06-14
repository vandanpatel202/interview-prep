from solution import Solution

sol = Solution()


# --- sample cases from leetcode (answer is unique, 1-indexed) ---

def test_sample_1():
    assert sol.twoSum([2, 7, 11, 15], 9) == [1, 2]


def test_sample_2():
    assert sol.twoSum([2, 3, 4], 6) == [1, 3]


def test_sample_3_negatives():
    assert sol.twoSum([-1, 0], -1) == [1, 2]


# --- edge cases ---

def test_two_elements_exact():
    assert sol.twoSum([1, 2], 3) == [1, 2]


def test_pair_at_end():
    assert sol.twoSum([1, 2, 3, 4, 6], 10) == [4, 5]


def test_all_same_value():
    # The two indices must differ, but the values can repeat
    assert sol.twoSum([5, 5, 5, 5], 10) == [1, 2]


def test_large_negative_target():
    assert sol.twoSum([-10, -3, 0, 5, 9], -13) == [1, 2]
