from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at both levels — sort inner lists, then sort outer."""
    return sorted([sorted(r) for r in results])


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.combinationSum2([10, 1, 2, 7, 6, 1, 5], 8)) == _canon(
        [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    )


def test_sample_2():
    assert _canon(sol.combinationSum2([2, 5, 2, 1, 2], 5)) == _canon(
        [[1, 2, 2], [5]]
    )


def test_sample_3_all_ones():
    assert _canon(sol.combinationSum2([1, 1, 1], 2)) == _canon([[1, 1]])


# --- edge cases ---

def test_no_solution():
    assert sol.combinationSum2([2, 4, 6], 5) == []


def test_single_candidate_exact():
    assert _canon(sol.combinationSum2([5], 5)) == _canon([[5]])


def test_single_candidate_miss():
    assert sol.combinationSum2([3], 5) == []
