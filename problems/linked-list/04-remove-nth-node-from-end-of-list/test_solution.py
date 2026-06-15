from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    head = from_list([1, 2, 3, 4, 5])
    assert to_list(sol.removeNthFromEnd(head, 2)) == [1, 2, 3, 5]


def test_sample_2_single():
    head = from_list([1])
    assert to_list(sol.removeNthFromEnd(head, 1)) == []


def test_sample_3_remove_head():
    head = from_list([1, 2])
    assert to_list(sol.removeNthFromEnd(head, 2)) == [2]


# --- edge cases ---

def test_remove_tail():
    head = from_list([1, 2, 3])
    assert to_list(sol.removeNthFromEnd(head, 1)) == [1, 2]


def test_remove_first_of_many():
    head = from_list([1, 2, 3, 4, 5])
    assert to_list(sol.removeNthFromEnd(head, 5)) == [2, 3, 4, 5]
