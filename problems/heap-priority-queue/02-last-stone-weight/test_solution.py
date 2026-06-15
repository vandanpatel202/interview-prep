from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.lastStoneWeight([2, 7, 4, 1, 8, 1]) == 1


def test_sample_2_single_stone():
    assert sol.lastStoneWeight([1]) == 1


def test_sample_3_two_equal_stones():
    assert sol.lastStoneWeight([2, 2]) == 0


# --- edge cases ---

def test_all_same_weight_even_count():
    assert sol.lastStoneWeight([3, 3, 3, 3]) == 0


def test_all_same_weight_odd_count():
    assert sol.lastStoneWeight([5, 5, 5]) == 5


def test_strictly_decreasing():
    # 10,9 -> 1; [8,7,6,5,1]; 8,7 -> 1; [6,5,1,1]; 6,5 -> 1; [1,1,1]; 1,1 -> 0; [1]
    assert sol.lastStoneWeight([10, 9, 8, 7, 6, 5]) == 1


def test_large_disparity():
    assert sol.lastStoneWeight([1, 1, 1, 1, 1000]) == 996
