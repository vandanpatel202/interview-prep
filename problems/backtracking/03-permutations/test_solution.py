from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at outer level only — inner order matters for permutations."""
    return sorted(results)


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.permute([1, 2, 3])) == _canon(
        [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    )


def test_sample_2():
    assert _canon(sol.permute([0, 1])) == _canon([[0, 1], [1, 0]])


def test_sample_3_single():
    assert _canon(sol.permute([1])) == _canon([[1]])


# --- edge cases ---

def test_negatives():
    assert _canon(sol.permute([-1, 1])) == _canon([[-1, 1], [1, -1]])


def test_four_elements_count():
    # 4! = 24 permutations
    result = sol.permute([1, 2, 3, 4])
    assert len(result) == 24
    # All permutations should be distinct
    assert len({tuple(p) for p in result}) == 24


def test_two_negatives():
    assert _canon(sol.permute([-2, -1])) == _canon([[-2, -1], [-1, -2]])
