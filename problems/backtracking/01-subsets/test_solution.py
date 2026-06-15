from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at both levels — sort inner lists, then sort outer."""
    return sorted([sorted(r) for r in results])


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.subsets([1, 2, 3])) == _canon(
        [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    )


def test_sample_2_single():
    assert _canon(sol.subsets([0])) == _canon([[], [0]])


def test_sample_3_pair():
    assert _canon(sol.subsets([1, 2])) == _canon([[], [1], [2], [1, 2]])


# --- edge cases ---

def test_negatives():
    assert _canon(sol.subsets([-1, 1])) == _canon([[], [-1], [1], [-1, 1]])


def test_four_elements_count():
    # 2^4 = 16 subsets
    result = sol.subsets([1, 2, 3, 4])
    assert len(result) == 16
    # Check empty + full are present
    canon = _canon(result)
    assert [] in canon
    assert [1, 2, 3, 4] in canon


def test_single_negative():
    assert _canon(sol.subsets([-5])) == _canon([[], [-5]])
