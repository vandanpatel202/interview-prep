from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_k_two():
    head = from_list([1, 2, 3, 4, 5])
    assert to_list(sol.reverseKGroup(head, 2)) == [2, 1, 4, 3, 5]


def test_sample_2_k_three():
    head = from_list([1, 2, 3, 4, 5])
    assert to_list(sol.reverseKGroup(head, 3)) == [3, 2, 1, 4, 5]


def test_sample_3_k_one_noop():
    head = from_list([1, 2, 3, 4, 5])
    assert to_list(sol.reverseKGroup(head, 1)) == [1, 2, 3, 4, 5]


# --- edge cases ---

def test_k_equals_length():
    head = from_list([1, 2, 3, 4])
    assert to_list(sol.reverseKGroup(head, 4)) == [4, 3, 2, 1]


def test_exact_multiple():
    head = from_list([1, 2, 3, 4, 5, 6])
    assert to_list(sol.reverseKGroup(head, 2)) == [2, 1, 4, 3, 6, 5]


def test_single_node():
    head = from_list([7])
    assert to_list(sol.reverseKGroup(head, 1)) == [7]
