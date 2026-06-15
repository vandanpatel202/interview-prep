from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_even():
    head = from_list([1, 2, 3, 4])
    sol.reorderList(head)
    assert to_list(head) == [1, 4, 2, 3]


def test_sample_2_odd():
    head = from_list([1, 2, 3, 4, 5])
    sol.reorderList(head)
    assert to_list(head) == [1, 5, 2, 4, 3]


def test_sample_3_single():
    head = from_list([1])
    sol.reorderList(head)
    assert to_list(head) == [1]


# --- edge cases ---

def test_two_nodes():
    head = from_list([1, 2])
    sol.reorderList(head)
    assert to_list(head) == [1, 2]


def test_six_nodes():
    head = from_list([1, 2, 3, 4, 5, 6])
    sol.reorderList(head)
    assert to_list(head) == [1, 6, 2, 5, 3, 4]
