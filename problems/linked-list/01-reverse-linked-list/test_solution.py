from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    head = from_list([1, 2, 3, 4, 5])
    assert to_list(sol.reverseList(head)) == [5, 4, 3, 2, 1]


def test_sample_2():
    head = from_list([1, 2])
    assert to_list(sol.reverseList(head)) == [2, 1]


def test_sample_3_empty():
    assert to_list(sol.reverseList(None)) == []


# --- edge cases ---

def test_single_node():
    head = from_list([42])
    assert to_list(sol.reverseList(head)) == [42]


def test_with_negatives():
    head = from_list([-1, 0, 1, -2, 2])
    assert to_list(sol.reverseList(head)) == [2, -2, 1, 0, -1]
