from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    l1 = from_list([1, 2, 4])
    l2 = from_list([1, 3, 4])
    assert to_list(sol.mergeTwoLists(l1, l2)) == [1, 1, 2, 3, 4, 4]


def test_sample_2_both_empty():
    assert to_list(sol.mergeTwoLists(None, None)) == []


def test_sample_3_one_empty():
    assert to_list(sol.mergeTwoLists(None, from_list([0]))) == [0]


# --- edge cases ---

def test_disjoint_ranges():
    l1 = from_list([1, 2, 3])
    l2 = from_list([4, 5, 6])
    assert to_list(sol.mergeTwoLists(l1, l2)) == [1, 2, 3, 4, 5, 6]


def test_negatives_and_duplicates():
    l1 = from_list([-3, -1, 2, 2])
    l2 = from_list([-2, 0, 2])
    assert to_list(sol.mergeTwoLists(l1, l2)) == [-3, -2, -1, 0, 2, 2, 2]
