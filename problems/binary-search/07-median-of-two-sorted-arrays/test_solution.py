from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_odd_total():
    assert sol.findMedianSortedArrays([1, 3], [2]) == 2.0


def test_sample_2_even_total():
    assert sol.findMedianSortedArrays([1, 2], [3, 4]) == 2.5


def test_sample_3_one_empty():
    assert sol.findMedianSortedArrays([], [1]) == 1.0


# --- edge cases ---

def test_other_empty():
    assert sol.findMedianSortedArrays([2, 4, 6], []) == 4.0


def test_disjoint_ranges():
    # merged = [1,2,3,4,5,6] -> median 3.5
    assert sol.findMedianSortedArrays([1, 2, 3], [4, 5, 6]) == 3.5


def test_with_negatives():
    # merged = [-5,-3,-1,0,2,4] -> median (-1 + 0)/2 = -0.5
    assert sol.findMedianSortedArrays([-5, -3, -1], [0, 2, 4]) == -0.5


def test_duplicates_across_arrays():
    # merged = [1,2,2,2,3] -> median 2
    assert sol.findMedianSortedArrays([1, 2, 3], [2, 2]) == 2.0
