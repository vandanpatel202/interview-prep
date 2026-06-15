from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.leastInterval(["A", "A", "A", "B", "B", "B"], 2) == 8


def test_sample_2_no_idle_needed():
    assert sol.leastInterval(["A", "C", "A", "B", "D", "B"], 1) == 6


def test_sample_3_no_cooldown():
    assert sol.leastInterval(["A", "A", "A", "B", "B", "B"], 0) == 6


# --- edge cases ---

def test_single_task_type():
    assert sol.leastInterval(["A", "A", "A", "A"], 2) == 10


def test_single_task():
    assert sol.leastInterval(["A"], 5) == 1


def test_all_unique_tasks():
    assert sol.leastInterval(["A", "B", "C", "D", "E"], 2) == 5


def test_multiple_tied_max_freq():
    # A:3, B:3, C:3 with n=2 -> ABC ABC ABC = 9
    assert sol.leastInterval(["A", "A", "A", "B", "B", "B", "C", "C", "C"], 2) == 9


def test_large_n_dominates():
    assert sol.leastInterval(["A", "A", "A", "B", "B", "B"], 50) == 104
