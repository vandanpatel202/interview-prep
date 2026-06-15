from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    lists = [from_list([1, 4, 5]), from_list([1, 3, 4]), from_list([2, 6])]
    assert to_list(sol.mergeKLists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]


def test_sample_2_empty_outer():
    assert to_list(sol.mergeKLists([])) == []


def test_sample_3_only_empty_inner():
    assert to_list(sol.mergeKLists([None])) == []


# --- edge cases ---

def test_single_list():
    lists = [from_list([1, 2, 3])]
    assert to_list(sol.mergeKLists(lists)) == [1, 2, 3]


def test_mixed_with_empties():
    lists = [None, from_list([1, 3]), None, from_list([2, 4])]
    assert to_list(sol.mergeKLists(lists)) == [1, 2, 3, 4]


def test_negatives():
    lists = [from_list([-5, -1, 2]), from_list([-3, 0, 3])]
    assert to_list(sol.mergeKLists(lists)) == [-5, -3, -1, 0, 2, 3]
