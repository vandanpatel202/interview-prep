from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at both levels — sort inner lists, then sort outer."""
    return sorted([sorted(r) for r in results])


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.combinationSum([2, 3, 6, 7], 7)) == _canon([[2, 2, 3], [7]])


def test_sample_2():
    assert _canon(sol.combinationSum([2, 3, 5], 8)) == _canon(
        [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    )


def test_sample_3_impossible():
    assert sol.combinationSum([2], 1) == []


# --- edge cases ---

def test_single_candidate_exact():
    assert _canon(sol.combinationSum([3], 9)) == _canon([[3, 3, 3]])


def test_target_equals_candidate():
    result = sol.combinationSum([5, 7, 9], 5)
    assert _canon(result) == _canon([[5]])


def test_multiple_solutions_small():
    assert _canon(sol.combinationSum([2, 4], 6)) == _canon([[2, 2, 2], [2, 4]])
