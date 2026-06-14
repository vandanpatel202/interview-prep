from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_basic():
    assert sol.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4


def test_sample_longer():
    assert sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


# --- edge cases ---

def test_empty():
    assert sol.longestConsecutive([]) == 0


def test_single_element():
    assert sol.longestConsecutive([42]) == 1


def test_all_duplicates():
    assert sol.longestConsecutive([5, 5, 5, 5]) == 1


def test_negatives():
    assert sol.longestConsecutive([-3, -2, -1, 0, 5]) == 4


def test_two_runs_pick_longer():
    # Runs: [1,2,3] (len 3) and [10,11,12,13,14] (len 5)
    assert sol.longestConsecutive([1, 2, 3, 10, 11, 12, 13, 14]) == 5


def test_already_sorted():
    assert sol.longestConsecutive([1, 2, 3, 4, 5]) == 5
