from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    l1 = from_list([2, 4, 3])
    l2 = from_list([5, 6, 4])
    assert to_list(sol.addTwoNumbers(l1, l2)) == [7, 0, 8]


def test_sample_2_zero():
    l1 = from_list([0])
    l2 = from_list([0])
    assert to_list(sol.addTwoNumbers(l1, l2)) == [0]


def test_sample_3_carry_grows_list():
    l1 = from_list([9, 9, 9, 9, 9, 9, 9])
    l2 = from_list([9, 9, 9, 9])
    assert to_list(sol.addTwoNumbers(l1, l2)) == [8, 9, 9, 9, 0, 0, 0, 1]


# --- edge cases ---

def test_different_lengths():
    l1 = from_list([1, 8])  # 81
    l2 = from_list([0])  # 0
    assert to_list(sol.addTwoNumbers(l1, l2)) == [1, 8]


def test_final_carry():
    l1 = from_list([5])
    l2 = from_list([5])
    assert to_list(sol.addTwoNumbers(l1, l2)) == [0, 1]
