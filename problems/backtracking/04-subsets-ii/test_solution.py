from solution import Solution

sol = Solution()


def _canon(results):
    """Order-insensitive at both levels — sort inner lists, then sort outer."""
    return sorted([sorted(r) for r in results])


# --- sample cases from leetcode ---

def test_sample_1():
    assert _canon(sol.subsetsWithDup([1, 2, 2])) == _canon(
        [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]]
    )


def test_sample_2_single():
    assert _canon(sol.subsetsWithDup([0])) == _canon([[], [0]])


def test_sample_3_many_dups():
    assert _canon(sol.subsetsWithDup([4, 4, 4, 1, 4])) == _canon(
        [
            [],
            [1],
            [4],
            [1, 4],
            [4, 4],
            [1, 4, 4],
            [4, 4, 4],
            [1, 4, 4, 4],
            [4, 4, 4, 4],
            [1, 4, 4, 4, 4],
        ]
    )


# --- edge cases ---

def test_all_same():
    assert _canon(sol.subsetsWithDup([2, 2, 2])) == _canon(
        [[], [2], [2, 2], [2, 2, 2]]
    )


def test_no_dups():
    assert _canon(sol.subsetsWithDup([1, 2])) == _canon([[], [1], [2], [1, 2]])


def test_negatives_with_dups():
    assert _canon(sol.subsetsWithDup([-1, -1])) == _canon([[], [-1], [-1, -1]])
