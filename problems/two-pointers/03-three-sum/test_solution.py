from solution import Solution

sol = Solution()


def _normalize(triplets):
    """Output order and within-triplet order are unconstrained — normalize for compare."""
    return sorted(sorted(t) for t in triplets)


# --- sample cases from leetcode ---

def test_sample_mixed():
    got = sol.threeSum([-1, 0, 1, 2, -1, -4])
    assert _normalize(got) == _normalize([[-1, -1, 2], [-1, 0, 1]])


def test_sample_no_solution():
    assert sol.threeSum([0, 1, 1]) == []


def test_sample_all_zeros():
    got = sol.threeSum([0, 0, 0])
    assert _normalize(got) == _normalize([[0, 0, 0]])


# --- edge cases ---

def test_minimum_length_no_solution():
    assert sol.threeSum([1, 2, 3]) == []


def test_minimum_length_with_solution():
    got = sol.threeSum([-1, 0, 1])
    assert _normalize(got) == _normalize([[-1, 0, 1]])


def test_many_duplicates_one_unique_triplet():
    got = sol.threeSum([-2, 0, 0, 2, 2])
    assert _normalize(got) == _normalize([[-2, 0, 2]])


def test_all_positive_no_solution():
    assert sol.threeSum([1, 2, 3, 4, 5]) == []


def test_extra_zeros_no_dup_in_output():
    # Multiple zeros shouldn't produce duplicate [0,0,0] triplets
    got = sol.threeSum([0, 0, 0, 0])
    assert _normalize(got) == _normalize([[0, 0, 0]])
